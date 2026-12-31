/*
 * YouTube 去广告（响应体脚本）
 *
 * 适用：Shadowrocket / Loon / QuantumultX / Stash / Egern，需开启二进制模式（binary-body-mode / binary-mode / binary_body）
 * 匹配：^https:\/\/youtubei\.googleapis\.com\/youtubei\/v1\/(browse|next|player|search|reel\/reel_watch_sequence|guide|get_watch)
 *
 * 只移除广告，不做任何会员功能解锁（不开启后台播放、画中画等 Premium 功能）：
 *   player / get_watch         删除贴片广告位 adPlacements、adSlots 与广告转化跟踪
 *   browse / next / search     删除首页、播放页推荐、搜索结果中的广告卡片
 *   reel_watch_sequence        删除 Shorts 中的广告条目
 *   guide                      删除导航中的 Premium 推广入口
 *
 * YouTube 的接口为 protobuf 二进制格式。本脚本只按字段号解析与广告相关的路径，
 * 其余字段原样保留，未修改时直接放行原始响应。
 * 字段号参考 Maasea/sgmodule（Apache-2.0）：https://github.com/Maasea/sgmodule
 */

(function () {
  "use strict";

  var isQX = typeof $task !== "undefined";
  var DROP = {};

  // ------------------------------------------------------------ protobuf 编解码

  function readVarint(buf, pos) {
    var value = 0, mul = 1, b;
    do {
      if (pos >= buf.length) throw new Error("varint 越界");
      b = buf[pos++];
      value += (b & 0x7f) * mul;
      mul *= 128;
    } while (b & 0x80);
    return [value, pos];
  }

  function varintBytes(n) {
    var out = [];
    while (n >= 128) {
      out.push((n % 128) | 128);
      n = Math.floor(n / 128);
    }
    out.push(n);
    return out;
  }

  // 解析一层消息：[{no, wt, raw, data, value}]，raw 为整个字段（含 tag），data 为长度前缀之后的内容
  function parse(buf) {
    var fields = [], pos = 0, r;
    while (pos < buf.length) {
      var start = pos;
      r = readVarint(buf, pos); pos = r[1];
      var no = Math.floor(r[0] / 8), wt = r[0] % 8, data = null, value = null;
      if (wt === 0) {
        r = readVarint(buf, pos); value = r[0]; pos = r[1];
      } else if (wt === 1) {
        pos += 8;
      } else if (wt === 5) {
        pos += 4;
      } else if (wt === 2) {
        r = readVarint(buf, pos); pos = r[1];
        data = buf.subarray(pos, pos + r[0]);
        pos += r[0];
      } else {
        throw new Error("不支持的 wire type " + wt);
      }
      if (pos > buf.length || no === 0) throw new Error("数据不完整");
      fields.push({ no: no, wt: wt, raw: buf.subarray(start, pos), data: data, value: value });
    }
    return fields;
  }

  function build(fields) {
    var chunks = [], total = 0;
    for (var i = 0; i < fields.length; i++) {
      var f = fields[i], c;
      if (f.newData) {
        var head = varintBytes(f.no * 8 + 2).concat(varintBytes(f.newData.length));
        c = new Uint8Array(head.length + f.newData.length);
        c.set(head, 0);
        c.set(f.newData, head.length);
      } else {
        c = f.raw;
      }
      chunks.push(c);
      total += c.length;
    }
    var out = new Uint8Array(total), off = 0;
    for (var j = 0; j < chunks.length; j++) {
      out.set(chunks[j], off);
      off += chunks[j].length;
    }
    return out;
  }

  // 按规则编辑一层消息。rules: {字段号: function(data) -> undefined 不变 | DROP 删除 | Uint8Array 替换}
  // 有改动时返回新的字节，没有改动返回 null
  function edit(buf, rules) {
    var fields = parse(buf), changed = false, out = [];
    for (var i = 0; i < fields.length; i++) {
      var f = fields[i], fn = rules[f.no];
      if (fn && f.wt === 2) {
        var res = fn(f.data);
        if (res === DROP) { changed = true; continue; }
        if (res) { changed = true; out.push({ no: f.no, newData: res }); continue; }
      }
      out.push(f);
    }
    return changed ? build(out) : null;
  }

  // 子消息编辑器；getRules 延迟求值，便于定义递归结构
  function msg(getRules) {
    return function (data) {
      return edit(data, getRules()) || undefined;
    };
  }

  function drop() {
    return DROP;
  }

  // 沿字段号路径取子消息
  function path(buf, nos) {
    for (var i = 0; i < nos.length; i++) {
      var hit = null, fields = parse(buf);
      for (var j = 0; j < fields.length; j++) {
        if (fields[j].no === nos[i] && fields[j].wt === 2) { hit = fields[j].data; break; }
      }
      if (!hit) return null;
      buf = hit;
    }
    return buf;
  }

  // ------------------------------------------------------------ 广告判断

  var PAGEAD = [112, 97, 103, 101, 97, 100]; // "pagead"，广告渲染器中的广告链接特征

  function hasPagead(buf) {
    if (buf.length < 1000) return false;
    var n = PAGEAD.length;
    outer: for (var i = 0; i <= buf.length - n; i++) {
      for (var k = 0; k < n; k++) {
        if (buf[i + k] !== PAGEAD[k]) continue outer;
      }
      return true;
    }
    return false;
  }

  var VIDEO_RENDERER = 153515154;  // RichItemContent 中的普通视频卡片
  var LYRICS_RENDERER = 465160965; // VideoContent 中的歌词渲染器（YouTube Music）

  // 信息流中的一项：非视频渲染器按其内容判断；视频卡片判断其 videoContent 中的其它渲染器
  function isAdItem(item) {
    var fields = parse(item);
    for (var i = 0; i < fields.length; i++) {
      if (fields[i].no !== VIDEO_RENDERER && fields[i].wt === 2) return hasPagead(fields[i].data);
    }
    var content = path(item, [VIDEO_RENDERER, 172660663, 1, 168777401, 5]);
    if (!content) return false;
    var cf = parse(content);
    for (var j = 0; j < cf.length; j++) {
      if (cf[j].no !== LYRICS_RENDERER && cf[j].wt === 2 && hasPagead(cf[j].data)) return true;
    }
    return false;
  }

  function filterItem(item) {
    return isAdItem(item) ? DROP : undefined;
  }

  // Shorts 条目：command.reelWatchEndpoint.adClientParams.isAd
  function filterShort(entry) {
    var p = path(entry, [1, 139608561, 16]);
    if (!p) return undefined;
    var fields = parse(p);
    for (var i = 0; i < fields.length; i++) {
      if (fields[i].no === 1 && fields[i].wt === 0 && fields[i].value) return DROP;
    }
    return undefined;
  }

  // 导航项：browseId 为 SPunlimited 的是 Premium 推广入口
  var PROMO_IDS = ["SPunlimited"];

  function filterGuideEntry(item) {
    var fields = parse(item);
    for (var i = 0; i < fields.length; i++) {
      if ((fields[i].no === 318370163 || fields[i].no === 117501096) && fields[i].wt === 2) {
        var bf = parse(fields[i].data); // guideEntryRenderer，字段 1 为 browseId
        for (var j = 0; j < bf.length; j++) {
          if (bf[j].no === 1 && bf[j].wt === 2 && PROMO_IDS.indexOf(ascii(bf[j].data)) !== -1) return DROP;
        }
      }
    }
    return undefined;
  }

  function ascii(buf) {
    var s = "";
    for (var i = 0; i < buf.length && i < 64; i++) s += String.fromCharCode(buf[i]);
    return s;
  }

  // ------------------------------------------------------------ 消息结构（仅广告相关路径）

  var ItemSection = msg(function () { return { 1: filterItem }; });
  var SectionList = msg(function () {
    return {
      1: msg(function () {
        return {
          50195462: ItemSection,                                                    // itemSectionRenderer
          51845067: msg(function () { return { 5: msg(function () { return { 51431404: ItemSection }; }) }; }) // shelf → reelShelf
        };
      })
    };
  });
  var Content = msg(function () {
    return {
      58173949: msg(function () {                                                    // singleColumnResultsRenderer
        return { 1: msg(function () { return { 58174010: msg(function () { return { 4: Content }; }) }; }) };
      }),
      49399797: SectionList                                                          // sectionListRenderer
    };
  });

  var Player = { 7: drop, 68: drop, 9: msg(function () { return { 18: drop }; }) };
  var Next = { 7: msg(function () { return { 51779735: msg(function () { return { 1: Content }; }) }; }), 8: Content };
  var GuideItem = msg(function () { return { 117866661: msg(function () { return { 1: filterGuideEntry }; }) }; });

  var HANDLERS = {
    "player": Player,
    "browse": { 9: Content, 10: Content },
    "next": Next,
    "search": { 4: Content, 7: msg(function () { return { 50195462: ItemSection, 49399797: SectionList }; }) },
    "reel/reel_watch_sequence": { 2: filterShort },
    "guide": { 4: GuideItem, 6: GuideItem },
    "get_watch": { 1: msg(function () { return { 2: msg(function () { return Player; }), 3: msg(function () { return Next; }) }; }) }
  };

  // ------------------------------------------------------------ 入口

  function getBody() {
    var body = isQX ? $response.bodyBytes : $response.body;
    var type = Object.prototype.toString.call(body);
    if (type === "[object ArrayBuffer]") return new Uint8Array(body);
    return type === "[object Uint8Array]" ? body : null;
  }

  function done(out) {
    if (!out) return $done({});
    if (isQX) return $done({ bodyBytes: out.buffer.slice(out.byteOffset, out.byteOffset + out.byteLength) });
    return $done({ body: out });
  }

  try {
    var m = /\/youtubei\/v1\/([\w\/]+)/.exec($request.url);
    var rules = m && HANDLERS[m[1]];
    var body = rules && getBody();
    done(body && body.length ? edit(body, rules) : null);
  } catch (e) {
    console.log("YouTube 去广告：" + e);
    $done({});
  }
})();
