(() => {
  var __getOwnPropNames = Object.getOwnPropertyNames;
  var __typeError = (msg) => {
    throw TypeError(msg);
  };
  var __commonJS = (cb, mod) => function __require() {
    try {
      return mod || (0, cb[__getOwnPropNames(cb)[0]])((mod = { exports: {} }).exports, mod), mod.exports;
    } catch (e) {
      throw mod = 0, e;
    }
  };
  var __accessCheck = (obj, member, msg) => member.has(obj) || __typeError("Cannot " + msg);
  var __privateGet = (obj, member, getter) => (__accessCheck(obj, member, "read from private field"), getter ? getter.call(obj) : member.get(obj));
  var __privateAdd = (obj, member, value) => member.has(obj) ? __typeError("Cannot add the same private member more than once") : member instanceof WeakSet ? member.add(obj) : member.set(obj, value);
  var __privateSet = (obj, member, value, setter) => (__accessCheck(obj, member, "write to private field"), setter ? setter.call(obj, value) : member.set(obj, value), value);

  // node_modules/@marp-team/marpit/lib/element.js
  var require_element = __commonJS({
    "node_modules/@marp-team/marpit/lib/element.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.marpitContainer = exports.default = void 0;
      var Element = class {
        /**
         * Create a Element instance.
         *
         * Element instance has compatibility with a plain object that is consists by
         * `tag` key and pairs of attribute names and values. A difference is whether
         * object has been frozen.
         *
         * ```js
         * import assert from 'assert'
         * import { Element } from 'marpit'
         *
         * const obj = { tag: 'div', class: 'marpit' }
         * const elm = new Element('div', { class: 'marpit' })
         *
         * // This assertion would pass.
         * assert.deepStrictEqual(obj, { ...elm })
         * ```
         *
         * @param {string} tag Tag name
         * @param {Object} [attributes={}] Tag attributes
         */
        constructor(tag, attributes = {}) {
          Object.defineProperties(this, {
            attributes: {
              value: attributes
            },
            tag: {
              enumerable: true,
              value: tag
            }
          });
          for (const attr of Object.keys(attributes)) {
            Object.defineProperty(this, attr, {
              enumerable: true,
              value: attributes[attr]
            });
          }
          Object.freeze(this);
        }
      };
      var marpitContainer = exports.marpitContainer = new Element("div", {
        class: "marpit"
      });
      var _default = exports.default = Element;
    }
  });

  // node_modules/mdurl/build/index.cjs.js
  var require_index_cjs = __commonJS({
    "node_modules/mdurl/build/index.cjs.js"(exports) {
      "use strict";
      var decodeCache = {};
      function getDecodeCache(exclude) {
        let cache = decodeCache[exclude];
        if (cache) {
          return cache;
        }
        cache = decodeCache[exclude] = [];
        for (let i = 0; i < 128; i++) {
          const ch = String.fromCharCode(i);
          cache.push(ch);
        }
        for (let i = 0; i < exclude.length; i++) {
          const ch = exclude.charCodeAt(i);
          cache[ch] = "%" + ("0" + ch.toString(16).toUpperCase()).slice(-2);
        }
        return cache;
      }
      function decode(string, exclude) {
        if (typeof exclude !== "string") {
          exclude = decode.defaultChars;
        }
        const cache = getDecodeCache(exclude);
        return string.replace(/(%[a-f0-9]{2})+/gi, function(seq) {
          let result = "";
          for (let i = 0, l = seq.length; i < l; i += 3) {
            const b1 = parseInt(seq.slice(i + 1, i + 3), 16);
            if (b1 < 128) {
              result += cache[b1];
              continue;
            }
            if ((b1 & 224) === 192 && i + 3 < l) {
              const b2 = parseInt(seq.slice(i + 4, i + 6), 16);
              if ((b2 & 192) === 128) {
                const chr = b1 << 6 & 1984 | b2 & 63;
                if (chr < 128) {
                  result += "\uFFFD\uFFFD";
                } else {
                  result += String.fromCharCode(chr);
                }
                i += 3;
                continue;
              }
            }
            if ((b1 & 240) === 224 && i + 6 < l) {
              const b2 = parseInt(seq.slice(i + 4, i + 6), 16);
              const b3 = parseInt(seq.slice(i + 7, i + 9), 16);
              if ((b2 & 192) === 128 && (b3 & 192) === 128) {
                const chr = b1 << 12 & 61440 | b2 << 6 & 4032 | b3 & 63;
                if (chr < 2048 || chr >= 55296 && chr <= 57343) {
                  result += "\uFFFD\uFFFD\uFFFD";
                } else {
                  result += String.fromCharCode(chr);
                }
                i += 6;
                continue;
              }
            }
            if ((b1 & 248) === 240 && i + 9 < l) {
              const b2 = parseInt(seq.slice(i + 4, i + 6), 16);
              const b3 = parseInt(seq.slice(i + 7, i + 9), 16);
              const b4 = parseInt(seq.slice(i + 10, i + 12), 16);
              if ((b2 & 192) === 128 && (b3 & 192) === 128 && (b4 & 192) === 128) {
                let chr = b1 << 18 & 1835008 | b2 << 12 & 258048 | b3 << 6 & 4032 | b4 & 63;
                if (chr < 65536 || chr > 1114111) {
                  result += "\uFFFD\uFFFD\uFFFD\uFFFD";
                } else {
                  chr -= 65536;
                  result += String.fromCharCode(55296 + (chr >> 10), 56320 + (chr & 1023));
                }
                i += 9;
                continue;
              }
            }
            result += "\uFFFD";
          }
          return result;
        });
      }
      decode.defaultChars = ";/?:@&=+$,#";
      decode.componentChars = "";
      var encodeCache = {};
      function getEncodeCache(exclude) {
        let cache = encodeCache[exclude];
        if (cache) {
          return cache;
        }
        cache = encodeCache[exclude] = [];
        for (let i = 0; i < 128; i++) {
          const ch = String.fromCharCode(i);
          if (/^[0-9a-z]$/i.test(ch)) {
            cache.push(ch);
          } else {
            cache.push("%" + ("0" + i.toString(16).toUpperCase()).slice(-2));
          }
        }
        for (let i = 0; i < exclude.length; i++) {
          cache[exclude.charCodeAt(i)] = exclude[i];
        }
        return cache;
      }
      function encode(string, exclude, keepEscaped) {
        if (typeof exclude !== "string") {
          keepEscaped = exclude;
          exclude = encode.defaultChars;
        }
        if (typeof keepEscaped === "undefined") {
          keepEscaped = true;
        }
        const cache = getEncodeCache(exclude);
        let result = "";
        for (let i = 0, l = string.length; i < l; i++) {
          const code = string.charCodeAt(i);
          if (keepEscaped && code === 37 && i + 2 < l) {
            if (/^[0-9a-f]{2}$/i.test(string.slice(i + 1, i + 3))) {
              result += string.slice(i, i + 3);
              i += 2;
              continue;
            }
          }
          if (code < 128) {
            result += cache[code];
            continue;
          }
          if (code >= 55296 && code <= 57343) {
            if (code >= 55296 && code <= 56319 && i + 1 < l) {
              const nextCode = string.charCodeAt(i + 1);
              if (nextCode >= 56320 && nextCode <= 57343) {
                result += encodeURIComponent(string[i] + string[i + 1]);
                i++;
                continue;
              }
            }
            result += "%EF%BF%BD";
            continue;
          }
          result += encodeURIComponent(string[i]);
        }
        return result;
      }
      encode.defaultChars = ";/?:@&=+$,-_.!~*'()#";
      encode.componentChars = "-_.!~*'()";
      function format(url) {
        let result = "";
        result += url.protocol || "";
        result += url.slashes ? "//" : "";
        result += url.auth ? url.auth + "@" : "";
        if (url.hostname && url.hostname.indexOf(":") !== -1) {
          result += "[" + url.hostname + "]";
        } else {
          result += url.hostname || "";
        }
        result += url.port ? ":" + url.port : "";
        result += url.pathname || "";
        result += url.search || "";
        result += url.hash || "";
        return result;
      }
      function Url() {
        this.protocol = null;
        this.slashes = null;
        this.auth = null;
        this.port = null;
        this.hostname = null;
        this.hash = null;
        this.search = null;
        this.pathname = null;
      }
      var protocolPattern = /^([a-z0-9.+-]+:)/i;
      var portPattern = /:[0-9]*$/;
      var simplePathPattern = /^(\/\/?(?!\/)[^\?\s]*)(\?[^\s]*)?$/;
      var delims = ["<", ">", '"', "`", " ", "\r", "\n", "	"];
      var unwise = ["{", "}", "|", "\\", "^", "`"].concat(delims);
      var autoEscape = ["'"].concat(unwise);
      var nonHostChars = ["%", "/", "?", ";", "#"].concat(autoEscape);
      var hostEndingChars = ["/", "?", "#"];
      var hostnameMaxLen = 255;
      var hostnamePartPattern = /^[+a-z0-9A-Z_-]{0,63}$/;
      var hostnamePartStart = /^([+a-z0-9A-Z_-]{0,63})(.*)$/;
      var hostlessProtocol = {
        javascript: true,
        "javascript:": true
      };
      var slashedProtocol = {
        http: true,
        https: true,
        ftp: true,
        gopher: true,
        file: true,
        "http:": true,
        "https:": true,
        "ftp:": true,
        "gopher:": true,
        "file:": true
      };
      function urlParse(url, slashesDenoteHost) {
        if (url && url instanceof Url) return url;
        const u = new Url();
        u.parse(url, slashesDenoteHost);
        return u;
      }
      Url.prototype.parse = function(url, slashesDenoteHost) {
        let lowerProto, hec, slashes;
        let rest = url;
        rest = rest.trim();
        if (!slashesDenoteHost && url.split("#").length === 1) {
          const simplePath = simplePathPattern.exec(rest);
          if (simplePath) {
            this.pathname = simplePath[1];
            if (simplePath[2]) {
              this.search = simplePath[2];
            }
            return this;
          }
        }
        let proto = protocolPattern.exec(rest);
        if (proto) {
          proto = proto[0];
          lowerProto = proto.toLowerCase();
          this.protocol = proto;
          rest = rest.substr(proto.length);
        }
        if (slashesDenoteHost || proto || rest.match(/^\/\/[^@\/]+@[^@\/]+/)) {
          slashes = rest.substr(0, 2) === "//";
          if (slashes && !(proto && hostlessProtocol[proto])) {
            rest = rest.substr(2);
            this.slashes = true;
          }
        }
        if (!hostlessProtocol[proto] && (slashes || proto && !slashedProtocol[proto])) {
          let hostEnd = -1;
          for (let i = 0; i < hostEndingChars.length; i++) {
            hec = rest.indexOf(hostEndingChars[i]);
            if (hec !== -1 && (hostEnd === -1 || hec < hostEnd)) {
              hostEnd = hec;
            }
          }
          let auth, atSign;
          if (hostEnd === -1) {
            atSign = rest.lastIndexOf("@");
          } else {
            atSign = rest.lastIndexOf("@", hostEnd);
          }
          if (atSign !== -1) {
            auth = rest.slice(0, atSign);
            rest = rest.slice(atSign + 1);
            this.auth = auth;
          }
          hostEnd = -1;
          for (let i = 0; i < nonHostChars.length; i++) {
            hec = rest.indexOf(nonHostChars[i]);
            if (hec !== -1 && (hostEnd === -1 || hec < hostEnd)) {
              hostEnd = hec;
            }
          }
          if (hostEnd === -1) {
            hostEnd = rest.length;
          }
          if (rest[hostEnd - 1] === ":") {
            hostEnd--;
          }
          const host = rest.slice(0, hostEnd);
          rest = rest.slice(hostEnd);
          this.parseHost(host);
          this.hostname = this.hostname || "";
          const ipv6Hostname = this.hostname[0] === "[" && this.hostname[this.hostname.length - 1] === "]";
          if (!ipv6Hostname) {
            const hostparts = this.hostname.split(/\./);
            for (let i = 0, l = hostparts.length; i < l; i++) {
              const part = hostparts[i];
              if (!part) {
                continue;
              }
              if (!part.match(hostnamePartPattern)) {
                let newpart = "";
                for (let j = 0, k = part.length; j < k; j++) {
                  if (part.charCodeAt(j) > 127) {
                    newpart += "x";
                  } else {
                    newpart += part[j];
                  }
                }
                if (!newpart.match(hostnamePartPattern)) {
                  const validParts = hostparts.slice(0, i);
                  const notHost = hostparts.slice(i + 1);
                  const bit = part.match(hostnamePartStart);
                  if (bit) {
                    validParts.push(bit[1]);
                    notHost.unshift(bit[2]);
                  }
                  if (notHost.length) {
                    rest = notHost.join(".") + rest;
                  }
                  this.hostname = validParts.join(".");
                  break;
                }
              }
            }
          }
          if (this.hostname.length > hostnameMaxLen) {
            this.hostname = "";
          }
          if (ipv6Hostname) {
            this.hostname = this.hostname.substr(1, this.hostname.length - 2);
          }
        }
        const hash = rest.indexOf("#");
        if (hash !== -1) {
          this.hash = rest.substr(hash);
          rest = rest.slice(0, hash);
        }
        const qm = rest.indexOf("?");
        if (qm !== -1) {
          this.search = rest.substr(qm);
          rest = rest.slice(0, qm);
        }
        if (rest) {
          this.pathname = rest;
        }
        if (slashedProtocol[lowerProto] && this.hostname && !this.pathname) {
          this.pathname = "";
        }
        return this;
      };
      Url.prototype.parseHost = function(host) {
        let port = portPattern.exec(host);
        if (port) {
          port = port[0];
          if (port !== ":") {
            this.port = port.substr(1);
          }
          host = host.substr(0, host.length - port.length);
        }
        if (host) {
          this.hostname = host;
        }
      };
      exports.decode = decode;
      exports.encode = encode;
      exports.format = format;
      exports.parse = urlParse;
    }
  });

  // node_modules/uc.micro/build/index.cjs.js
  var require_index_cjs2 = __commonJS({
    "node_modules/uc.micro/build/index.cjs.js"(exports) {
      "use strict";
      var regex$5 = /[\0-\uD7FF\uE000-\uFFFF]|[\uD800-\uDBFF][\uDC00-\uDFFF]|[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?:[^\uD800-\uDBFF]|^)[\uDC00-\uDFFF]/;
      var regex$4 = /[\0-\x1F\x7F-\x9F]/;
      var regex$3 = /[\xAD\u0600-\u0605\u061C\u06DD\u070F\u0890\u0891\u08E2\u180E\u200B-\u200F\u202A-\u202E\u2060-\u2064\u2066-\u206F\uFEFF\uFFF9-\uFFFB]|\uD804[\uDCBD\uDCCD]|\uD80D[\uDC30-\uDC3F]|\uD82F[\uDCA0-\uDCA3]|\uD834[\uDD73-\uDD7A]|\uDB40[\uDC01\uDC20-\uDC7F]/;
      var regex$2 = /[!-#%-\*,-\/:;\?@\[-\]_\{\}\xA1\xA7\xAB\xB6\xB7\xBB\xBF\u037E\u0387\u055A-\u055F\u0589\u058A\u05BE\u05C0\u05C3\u05C6\u05F3\u05F4\u0609\u060A\u060C\u060D\u061B\u061D-\u061F\u066A-\u066D\u06D4\u0700-\u070D\u07F7-\u07F9\u0830-\u083E\u085E\u0964\u0965\u0970\u09FD\u0A76\u0AF0\u0C77\u0C84\u0DF4\u0E4F\u0E5A\u0E5B\u0F04-\u0F12\u0F14\u0F3A-\u0F3D\u0F85\u0FD0-\u0FD4\u0FD9\u0FDA\u104A-\u104F\u10FB\u1360-\u1368\u1400\u166E\u169B\u169C\u16EB-\u16ED\u1735\u1736\u17D4-\u17D6\u17D8-\u17DA\u1800-\u180A\u1944\u1945\u1A1E\u1A1F\u1AA0-\u1AA6\u1AA8-\u1AAD\u1B5A-\u1B60\u1B7D\u1B7E\u1BFC-\u1BFF\u1C3B-\u1C3F\u1C7E\u1C7F\u1CC0-\u1CC7\u1CD3\u2010-\u2027\u2030-\u2043\u2045-\u2051\u2053-\u205E\u207D\u207E\u208D\u208E\u2308-\u230B\u2329\u232A\u2768-\u2775\u27C5\u27C6\u27E6-\u27EF\u2983-\u2998\u29D8-\u29DB\u29FC\u29FD\u2CF9-\u2CFC\u2CFE\u2CFF\u2D70\u2E00-\u2E2E\u2E30-\u2E4F\u2E52-\u2E5D\u3001-\u3003\u3008-\u3011\u3014-\u301F\u3030\u303D\u30A0\u30FB\uA4FE\uA4FF\uA60D-\uA60F\uA673\uA67E\uA6F2-\uA6F7\uA874-\uA877\uA8CE\uA8CF\uA8F8-\uA8FA\uA8FC\uA92E\uA92F\uA95F\uA9C1-\uA9CD\uA9DE\uA9DF\uAA5C-\uAA5F\uAADE\uAADF\uAAF0\uAAF1\uABEB\uFD3E\uFD3F\uFE10-\uFE19\uFE30-\uFE52\uFE54-\uFE61\uFE63\uFE68\uFE6A\uFE6B\uFF01-\uFF03\uFF05-\uFF0A\uFF0C-\uFF0F\uFF1A\uFF1B\uFF1F\uFF20\uFF3B-\uFF3D\uFF3F\uFF5B\uFF5D\uFF5F-\uFF65]|\uD800[\uDD00-\uDD02\uDF9F\uDFD0]|\uD801\uDD6F|\uD802[\uDC57\uDD1F\uDD3F\uDE50-\uDE58\uDE7F\uDEF0-\uDEF6\uDF39-\uDF3F\uDF99-\uDF9C]|\uD803[\uDEAD\uDF55-\uDF59\uDF86-\uDF89]|\uD804[\uDC47-\uDC4D\uDCBB\uDCBC\uDCBE-\uDCC1\uDD40-\uDD43\uDD74\uDD75\uDDC5-\uDDC8\uDDCD\uDDDB\uDDDD-\uDDDF\uDE38-\uDE3D\uDEA9]|\uD805[\uDC4B-\uDC4F\uDC5A\uDC5B\uDC5D\uDCC6\uDDC1-\uDDD7\uDE41-\uDE43\uDE60-\uDE6C\uDEB9\uDF3C-\uDF3E]|\uD806[\uDC3B\uDD44-\uDD46\uDDE2\uDE3F-\uDE46\uDE9A-\uDE9C\uDE9E-\uDEA2\uDF00-\uDF09]|\uD807[\uDC41-\uDC45\uDC70\uDC71\uDEF7\uDEF8\uDF43-\uDF4F\uDFFF]|\uD809[\uDC70-\uDC74]|\uD80B[\uDFF1\uDFF2]|\uD81A[\uDE6E\uDE6F\uDEF5\uDF37-\uDF3B\uDF44]|\uD81B[\uDE97-\uDE9A\uDFE2]|\uD82F\uDC9F|\uD836[\uDE87-\uDE8B]|\uD83A[\uDD5E\uDD5F]/;
      var regex$1 = /[\$\+<->\^`\|~\xA2-\xA6\xA8\xA9\xAC\xAE-\xB1\xB4\xB8\xD7\xF7\u02C2-\u02C5\u02D2-\u02DF\u02E5-\u02EB\u02ED\u02EF-\u02FF\u0375\u0384\u0385\u03F6\u0482\u058D-\u058F\u0606-\u0608\u060B\u060E\u060F\u06DE\u06E9\u06FD\u06FE\u07F6\u07FE\u07FF\u0888\u09F2\u09F3\u09FA\u09FB\u0AF1\u0B70\u0BF3-\u0BFA\u0C7F\u0D4F\u0D79\u0E3F\u0F01-\u0F03\u0F13\u0F15-\u0F17\u0F1A-\u0F1F\u0F34\u0F36\u0F38\u0FBE-\u0FC5\u0FC7-\u0FCC\u0FCE\u0FCF\u0FD5-\u0FD8\u109E\u109F\u1390-\u1399\u166D\u17DB\u1940\u19DE-\u19FF\u1B61-\u1B6A\u1B74-\u1B7C\u1FBD\u1FBF-\u1FC1\u1FCD-\u1FCF\u1FDD-\u1FDF\u1FED-\u1FEF\u1FFD\u1FFE\u2044\u2052\u207A-\u207C\u208A-\u208C\u20A0-\u20C0\u2100\u2101\u2103-\u2106\u2108\u2109\u2114\u2116-\u2118\u211E-\u2123\u2125\u2127\u2129\u212E\u213A\u213B\u2140-\u2144\u214A-\u214D\u214F\u218A\u218B\u2190-\u2307\u230C-\u2328\u232B-\u2426\u2440-\u244A\u249C-\u24E9\u2500-\u2767\u2794-\u27C4\u27C7-\u27E5\u27F0-\u2982\u2999-\u29D7\u29DC-\u29FB\u29FE-\u2B73\u2B76-\u2B95\u2B97-\u2BFF\u2CE5-\u2CEA\u2E50\u2E51\u2E80-\u2E99\u2E9B-\u2EF3\u2F00-\u2FD5\u2FF0-\u2FFF\u3004\u3012\u3013\u3020\u3036\u3037\u303E\u303F\u309B\u309C\u3190\u3191\u3196-\u319F\u31C0-\u31E3\u31EF\u3200-\u321E\u322A-\u3247\u3250\u3260-\u327F\u328A-\u32B0\u32C0-\u33FF\u4DC0-\u4DFF\uA490-\uA4C6\uA700-\uA716\uA720\uA721\uA789\uA78A\uA828-\uA82B\uA836-\uA839\uAA77-\uAA79\uAB5B\uAB6A\uAB6B\uFB29\uFBB2-\uFBC2\uFD40-\uFD4F\uFDCF\uFDFC-\uFDFF\uFE62\uFE64-\uFE66\uFE69\uFF04\uFF0B\uFF1C-\uFF1E\uFF3E\uFF40\uFF5C\uFF5E\uFFE0-\uFFE6\uFFE8-\uFFEE\uFFFC\uFFFD]|\uD800[\uDD37-\uDD3F\uDD79-\uDD89\uDD8C-\uDD8E\uDD90-\uDD9C\uDDA0\uDDD0-\uDDFC]|\uD802[\uDC77\uDC78\uDEC8]|\uD805\uDF3F|\uD807[\uDFD5-\uDFF1]|\uD81A[\uDF3C-\uDF3F\uDF45]|\uD82F\uDC9C|\uD833[\uDF50-\uDFC3]|\uD834[\uDC00-\uDCF5\uDD00-\uDD26\uDD29-\uDD64\uDD6A-\uDD6C\uDD83\uDD84\uDD8C-\uDDA9\uDDAE-\uDDEA\uDE00-\uDE41\uDE45\uDF00-\uDF56]|\uD835[\uDEC1\uDEDB\uDEFB\uDF15\uDF35\uDF4F\uDF6F\uDF89\uDFA9\uDFC3]|\uD836[\uDC00-\uDDFF\uDE37-\uDE3A\uDE6D-\uDE74\uDE76-\uDE83\uDE85\uDE86]|\uD838[\uDD4F\uDEFF]|\uD83B[\uDCAC\uDCB0\uDD2E\uDEF0\uDEF1]|\uD83C[\uDC00-\uDC2B\uDC30-\uDC93\uDCA0-\uDCAE\uDCB1-\uDCBF\uDCC1-\uDCCF\uDCD1-\uDCF5\uDD0D-\uDDAD\uDDE6-\uDE02\uDE10-\uDE3B\uDE40-\uDE48\uDE50\uDE51\uDE60-\uDE65\uDF00-\uDFFF]|\uD83D[\uDC00-\uDED7\uDEDC-\uDEEC\uDEF0-\uDEFC\uDF00-\uDF76\uDF7B-\uDFD9\uDFE0-\uDFEB\uDFF0]|\uD83E[\uDC00-\uDC0B\uDC10-\uDC47\uDC50-\uDC59\uDC60-\uDC87\uDC90-\uDCAD\uDCB0\uDCB1\uDD00-\uDE53\uDE60-\uDE6D\uDE70-\uDE7C\uDE80-\uDE88\uDE90-\uDEBD\uDEBF-\uDEC5\uDECE-\uDEDB\uDEE0-\uDEE8\uDEF0-\uDEF8\uDF00-\uDF92\uDF94-\uDFCA]/;
      var regex = /[ \xA0\u1680\u2000-\u200A\u2028\u2029\u202F\u205F\u3000]/;
      exports.Any = regex$5;
      exports.Cc = regex$4;
      exports.Cf = regex$3;
      exports.P = regex$2;
      exports.S = regex$1;
      exports.Z = regex;
    }
  });

  // node_modules/entities/lib/generated/decode-data-html.js
  var require_decode_data_html = __commonJS({
    "node_modules/entities/lib/generated/decode-data-html.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = new Uint16Array(
        // prettier-ignore
        '\u1D41<\xD5\u0131\u028A\u049D\u057B\u05D0\u0675\u06DE\u07A2\u07D6\u080F\u0A4A\u0A91\u0DA1\u0E6D\u0F09\u0F26\u10CA\u1228\u12E1\u1415\u149D\u14C3\u14DF\u1525\0\0\0\0\0\0\u156B\u16CD\u198D\u1C12\u1DDD\u1F7E\u2060\u21B0\u228D\u23C0\u23FB\u2442\u2824\u2912\u2D08\u2E48\u2FCE\u3016\u32BA\u3639\u37AC\u38FE\u3A28\u3A71\u3AE0\u3B2E\u0800EMabcfglmnoprstu\\bfms\x7F\x84\x8B\x90\x95\x98\xA6\xB3\xB9\xC8\xCFlig\u803B\xC6\u40C6P\u803B&\u4026cute\u803B\xC1\u40C1reve;\u4102\u0100iyx}rc\u803B\xC2\u40C2;\u4410r;\uC000\u{1D504}rave\u803B\xC0\u40C0pha;\u4391acr;\u4100d;\u6A53\u0100gp\x9D\xA1on;\u4104f;\uC000\u{1D538}plyFunction;\u6061ing\u803B\xC5\u40C5\u0100cs\xBE\xC3r;\uC000\u{1D49C}ign;\u6254ilde\u803B\xC3\u40C3ml\u803B\xC4\u40C4\u0400aceforsu\xE5\xFB\xFE\u0117\u011C\u0122\u0127\u012A\u0100cr\xEA\xF2kslash;\u6216\u0176\xF6\xF8;\u6AE7ed;\u6306y;\u4411\u0180crt\u0105\u010B\u0114ause;\u6235noullis;\u612Ca;\u4392r;\uC000\u{1D505}pf;\uC000\u{1D539}eve;\u42D8c\xF2\u0113mpeq;\u624E\u0700HOacdefhilorsu\u014D\u0151\u0156\u0180\u019E\u01A2\u01B5\u01B7\u01BA\u01DC\u0215\u0273\u0278\u027Ecy;\u4427PY\u803B\xA9\u40A9\u0180cpy\u015D\u0162\u017Aute;\u4106\u0100;i\u0167\u0168\u62D2talDifferentialD;\u6145leys;\u612D\u0200aeio\u0189\u018E\u0194\u0198ron;\u410Cdil\u803B\xC7\u40C7rc;\u4108nint;\u6230ot;\u410A\u0100dn\u01A7\u01ADilla;\u40B8terDot;\u40B7\xF2\u017Fi;\u43A7rcle\u0200DMPT\u01C7\u01CB\u01D1\u01D6ot;\u6299inus;\u6296lus;\u6295imes;\u6297o\u0100cs\u01E2\u01F8kwiseContourIntegral;\u6232eCurly\u0100DQ\u0203\u020FoubleQuote;\u601Duote;\u6019\u0200lnpu\u021E\u0228\u0247\u0255on\u0100;e\u0225\u0226\u6237;\u6A74\u0180git\u022F\u0236\u023Aruent;\u6261nt;\u622FourIntegral;\u622E\u0100fr\u024C\u024E;\u6102oduct;\u6210nterClockwiseContourIntegral;\u6233oss;\u6A2Fcr;\uC000\u{1D49E}p\u0100;C\u0284\u0285\u62D3ap;\u624D\u0580DJSZacefios\u02A0\u02AC\u02B0\u02B4\u02B8\u02CB\u02D7\u02E1\u02E6\u0333\u048D\u0100;o\u0179\u02A5trahd;\u6911cy;\u4402cy;\u4405cy;\u440F\u0180grs\u02BF\u02C4\u02C7ger;\u6021r;\u61A1hv;\u6AE4\u0100ay\u02D0\u02D5ron;\u410E;\u4414l\u0100;t\u02DD\u02DE\u6207a;\u4394r;\uC000\u{1D507}\u0100af\u02EB\u0327\u0100cm\u02F0\u0322ritical\u0200ADGT\u0300\u0306\u0316\u031Ccute;\u40B4o\u0174\u030B\u030D;\u42D9bleAcute;\u42DDrave;\u4060ilde;\u42DCond;\u62C4ferentialD;\u6146\u0470\u033D\0\0\0\u0342\u0354\0\u0405f;\uC000\u{1D53B}\u0180;DE\u0348\u0349\u034D\u40A8ot;\u60DCqual;\u6250ble\u0300CDLRUV\u0363\u0372\u0382\u03CF\u03E2\u03F8ontourIntegra\xEC\u0239o\u0274\u0379\0\0\u037B\xBB\u0349nArrow;\u61D3\u0100eo\u0387\u03A4ft\u0180ART\u0390\u0396\u03A1rrow;\u61D0ightArrow;\u61D4e\xE5\u02CAng\u0100LR\u03AB\u03C4eft\u0100AR\u03B3\u03B9rrow;\u67F8ightArrow;\u67FAightArrow;\u67F9ight\u0100AT\u03D8\u03DErrow;\u61D2ee;\u62A8p\u0241\u03E9\0\0\u03EFrrow;\u61D1ownArrow;\u61D5erticalBar;\u6225n\u0300ABLRTa\u0412\u042A\u0430\u045E\u047F\u037Crrow\u0180;BU\u041D\u041E\u0422\u6193ar;\u6913pArrow;\u61F5reve;\u4311eft\u02D2\u043A\0\u0446\0\u0450ightVector;\u6950eeVector;\u695Eector\u0100;B\u0459\u045A\u61BDar;\u6956ight\u01D4\u0467\0\u0471eeVector;\u695Fector\u0100;B\u047A\u047B\u61C1ar;\u6957ee\u0100;A\u0486\u0487\u62A4rrow;\u61A7\u0100ct\u0492\u0497r;\uC000\u{1D49F}rok;\u4110\u0800NTacdfglmopqstux\u04BD\u04C0\u04C4\u04CB\u04DE\u04E2\u04E7\u04EE\u04F5\u0521\u052F\u0536\u0552\u055D\u0560\u0565G;\u414AH\u803B\xD0\u40D0cute\u803B\xC9\u40C9\u0180aiy\u04D2\u04D7\u04DCron;\u411Arc\u803B\xCA\u40CA;\u442Dot;\u4116r;\uC000\u{1D508}rave\u803B\xC8\u40C8ement;\u6208\u0100ap\u04FA\u04FEcr;\u4112ty\u0253\u0506\0\0\u0512mallSquare;\u65FBerySmallSquare;\u65AB\u0100gp\u0526\u052Aon;\u4118f;\uC000\u{1D53C}silon;\u4395u\u0100ai\u053C\u0549l\u0100;T\u0542\u0543\u6A75ilde;\u6242librium;\u61CC\u0100ci\u0557\u055Ar;\u6130m;\u6A73a;\u4397ml\u803B\xCB\u40CB\u0100ip\u056A\u056Fsts;\u6203onentialE;\u6147\u0280cfios\u0585\u0588\u058D\u05B2\u05CCy;\u4424r;\uC000\u{1D509}lled\u0253\u0597\0\0\u05A3mallSquare;\u65FCerySmallSquare;\u65AA\u0370\u05BA\0\u05BF\0\0\u05C4f;\uC000\u{1D53D}All;\u6200riertrf;\u6131c\xF2\u05CB\u0600JTabcdfgorst\u05E8\u05EC\u05EF\u05FA\u0600\u0612\u0616\u061B\u061D\u0623\u066C\u0672cy;\u4403\u803B>\u403Emma\u0100;d\u05F7\u05F8\u4393;\u43DCreve;\u411E\u0180eiy\u0607\u060C\u0610dil;\u4122rc;\u411C;\u4413ot;\u4120r;\uC000\u{1D50A};\u62D9pf;\uC000\u{1D53E}eater\u0300EFGLST\u0635\u0644\u064E\u0656\u065B\u0666qual\u0100;L\u063E\u063F\u6265ess;\u62DBullEqual;\u6267reater;\u6AA2ess;\u6277lantEqual;\u6A7Eilde;\u6273cr;\uC000\u{1D4A2};\u626B\u0400Aacfiosu\u0685\u068B\u0696\u069B\u069E\u06AA\u06BE\u06CARDcy;\u442A\u0100ct\u0690\u0694ek;\u42C7;\u405Eirc;\u4124r;\u610ClbertSpace;\u610B\u01F0\u06AF\0\u06B2f;\u610DizontalLine;\u6500\u0100ct\u06C3\u06C5\xF2\u06A9rok;\u4126mp\u0144\u06D0\u06D8ownHum\xF0\u012Fqual;\u624F\u0700EJOacdfgmnostu\u06FA\u06FE\u0703\u0707\u070E\u071A\u071E\u0721\u0728\u0744\u0778\u078B\u078F\u0795cy;\u4415lig;\u4132cy;\u4401cute\u803B\xCD\u40CD\u0100iy\u0713\u0718rc\u803B\xCE\u40CE;\u4418ot;\u4130r;\u6111rave\u803B\xCC\u40CC\u0180;ap\u0720\u072F\u073F\u0100cg\u0734\u0737r;\u412AinaryI;\u6148lie\xF3\u03DD\u01F4\u0749\0\u0762\u0100;e\u074D\u074E\u622C\u0100gr\u0753\u0758ral;\u622Bsection;\u62C2isible\u0100CT\u076C\u0772omma;\u6063imes;\u6062\u0180gpt\u077F\u0783\u0788on;\u412Ef;\uC000\u{1D540}a;\u4399cr;\u6110ilde;\u4128\u01EB\u079A\0\u079Ecy;\u4406l\u803B\xCF\u40CF\u0280cfosu\u07AC\u07B7\u07BC\u07C2\u07D0\u0100iy\u07B1\u07B5rc;\u4134;\u4419r;\uC000\u{1D50D}pf;\uC000\u{1D541}\u01E3\u07C7\0\u07CCr;\uC000\u{1D4A5}rcy;\u4408kcy;\u4404\u0380HJacfos\u07E4\u07E8\u07EC\u07F1\u07FD\u0802\u0808cy;\u4425cy;\u440Cppa;\u439A\u0100ey\u07F6\u07FBdil;\u4136;\u441Ar;\uC000\u{1D50E}pf;\uC000\u{1D542}cr;\uC000\u{1D4A6}\u0580JTaceflmost\u0825\u0829\u082C\u0850\u0863\u09B3\u09B8\u09C7\u09CD\u0A37\u0A47cy;\u4409\u803B<\u403C\u0280cmnpr\u0837\u083C\u0841\u0844\u084Dute;\u4139bda;\u439Bg;\u67EAlacetrf;\u6112r;\u619E\u0180aey\u0857\u085C\u0861ron;\u413Ddil;\u413B;\u441B\u0100fs\u0868\u0970t\u0500ACDFRTUVar\u087E\u08A9\u08B1\u08E0\u08E6\u08FC\u092F\u095B\u0390\u096A\u0100nr\u0883\u088FgleBracket;\u67E8row\u0180;BR\u0899\u089A\u089E\u6190ar;\u61E4ightArrow;\u61C6eiling;\u6308o\u01F5\u08B7\0\u08C3bleBracket;\u67E6n\u01D4\u08C8\0\u08D2eeVector;\u6961ector\u0100;B\u08DB\u08DC\u61C3ar;\u6959loor;\u630Aight\u0100AV\u08EF\u08F5rrow;\u6194ector;\u694E\u0100er\u0901\u0917e\u0180;AV\u0909\u090A\u0910\u62A3rrow;\u61A4ector;\u695Aiangle\u0180;BE\u0924\u0925\u0929\u62B2ar;\u69CFqual;\u62B4p\u0180DTV\u0937\u0942\u094CownVector;\u6951eeVector;\u6960ector\u0100;B\u0956\u0957\u61BFar;\u6958ector\u0100;B\u0965\u0966\u61BCar;\u6952ight\xE1\u039Cs\u0300EFGLST\u097E\u098B\u0995\u099D\u09A2\u09ADqualGreater;\u62DAullEqual;\u6266reater;\u6276ess;\u6AA1lantEqual;\u6A7Dilde;\u6272r;\uC000\u{1D50F}\u0100;e\u09BD\u09BE\u62D8ftarrow;\u61DAidot;\u413F\u0180npw\u09D4\u0A16\u0A1Bg\u0200LRlr\u09DE\u09F7\u0A02\u0A10eft\u0100AR\u09E6\u09ECrrow;\u67F5ightArrow;\u67F7ightArrow;\u67F6eft\u0100ar\u03B3\u0A0Aight\xE1\u03BFight\xE1\u03CAf;\uC000\u{1D543}er\u0100LR\u0A22\u0A2CeftArrow;\u6199ightArrow;\u6198\u0180cht\u0A3E\u0A40\u0A42\xF2\u084C;\u61B0rok;\u4141;\u626A\u0400acefiosu\u0A5A\u0A5D\u0A60\u0A77\u0A7C\u0A85\u0A8B\u0A8Ep;\u6905y;\u441C\u0100dl\u0A65\u0A6FiumSpace;\u605Flintrf;\u6133r;\uC000\u{1D510}nusPlus;\u6213pf;\uC000\u{1D544}c\xF2\u0A76;\u439C\u0480Jacefostu\u0AA3\u0AA7\u0AAD\u0AC0\u0B14\u0B19\u0D91\u0D97\u0D9Ecy;\u440Acute;\u4143\u0180aey\u0AB4\u0AB9\u0ABEron;\u4147dil;\u4145;\u441D\u0180gsw\u0AC7\u0AF0\u0B0Eative\u0180MTV\u0AD3\u0ADF\u0AE8ediumSpace;\u600Bhi\u0100cn\u0AE6\u0AD8\xEB\u0AD9eryThi\xEE\u0AD9ted\u0100GL\u0AF8\u0B06reaterGreate\xF2\u0673essLes\xF3\u0A48Line;\u400Ar;\uC000\u{1D511}\u0200Bnpt\u0B22\u0B28\u0B37\u0B3Areak;\u6060BreakingSpace;\u40A0f;\u6115\u0680;CDEGHLNPRSTV\u0B55\u0B56\u0B6A\u0B7C\u0BA1\u0BEB\u0C04\u0C5E\u0C84\u0CA6\u0CD8\u0D61\u0D85\u6AEC\u0100ou\u0B5B\u0B64ngruent;\u6262pCap;\u626DoubleVerticalBar;\u6226\u0180lqx\u0B83\u0B8A\u0B9Bement;\u6209ual\u0100;T\u0B92\u0B93\u6260ilde;\uC000\u2242\u0338ists;\u6204reater\u0380;EFGLST\u0BB6\u0BB7\u0BBD\u0BC9\u0BD3\u0BD8\u0BE5\u626Fqual;\u6271ullEqual;\uC000\u2267\u0338reater;\uC000\u226B\u0338ess;\u6279lantEqual;\uC000\u2A7E\u0338ilde;\u6275ump\u0144\u0BF2\u0BFDownHump;\uC000\u224E\u0338qual;\uC000\u224F\u0338e\u0100fs\u0C0A\u0C27tTriangle\u0180;BE\u0C1A\u0C1B\u0C21\u62EAar;\uC000\u29CF\u0338qual;\u62ECs\u0300;EGLST\u0C35\u0C36\u0C3C\u0C44\u0C4B\u0C58\u626Equal;\u6270reater;\u6278ess;\uC000\u226A\u0338lantEqual;\uC000\u2A7D\u0338ilde;\u6274ested\u0100GL\u0C68\u0C79reaterGreater;\uC000\u2AA2\u0338essLess;\uC000\u2AA1\u0338recedes\u0180;ES\u0C92\u0C93\u0C9B\u6280qual;\uC000\u2AAF\u0338lantEqual;\u62E0\u0100ei\u0CAB\u0CB9verseElement;\u620CghtTriangle\u0180;BE\u0CCB\u0CCC\u0CD2\u62EBar;\uC000\u29D0\u0338qual;\u62ED\u0100qu\u0CDD\u0D0CuareSu\u0100bp\u0CE8\u0CF9set\u0100;E\u0CF0\u0CF3\uC000\u228F\u0338qual;\u62E2erset\u0100;E\u0D03\u0D06\uC000\u2290\u0338qual;\u62E3\u0180bcp\u0D13\u0D24\u0D4Eset\u0100;E\u0D1B\u0D1E\uC000\u2282\u20D2qual;\u6288ceeds\u0200;EST\u0D32\u0D33\u0D3B\u0D46\u6281qual;\uC000\u2AB0\u0338lantEqual;\u62E1ilde;\uC000\u227F\u0338erset\u0100;E\u0D58\u0D5B\uC000\u2283\u20D2qual;\u6289ilde\u0200;EFT\u0D6E\u0D6F\u0D75\u0D7F\u6241qual;\u6244ullEqual;\u6247ilde;\u6249erticalBar;\u6224cr;\uC000\u{1D4A9}ilde\u803B\xD1\u40D1;\u439D\u0700Eacdfgmoprstuv\u0DBD\u0DC2\u0DC9\u0DD5\u0DDB\u0DE0\u0DE7\u0DFC\u0E02\u0E20\u0E22\u0E32\u0E3F\u0E44lig;\u4152cute\u803B\xD3\u40D3\u0100iy\u0DCE\u0DD3rc\u803B\xD4\u40D4;\u441Eblac;\u4150r;\uC000\u{1D512}rave\u803B\xD2\u40D2\u0180aei\u0DEE\u0DF2\u0DF6cr;\u414Cga;\u43A9cron;\u439Fpf;\uC000\u{1D546}enCurly\u0100DQ\u0E0E\u0E1AoubleQuote;\u601Cuote;\u6018;\u6A54\u0100cl\u0E27\u0E2Cr;\uC000\u{1D4AA}ash\u803B\xD8\u40D8i\u016C\u0E37\u0E3Cde\u803B\xD5\u40D5es;\u6A37ml\u803B\xD6\u40D6er\u0100BP\u0E4B\u0E60\u0100ar\u0E50\u0E53r;\u603Eac\u0100ek\u0E5A\u0E5C;\u63DEet;\u63B4arenthesis;\u63DC\u0480acfhilors\u0E7F\u0E87\u0E8A\u0E8F\u0E92\u0E94\u0E9D\u0EB0\u0EFCrtialD;\u6202y;\u441Fr;\uC000\u{1D513}i;\u43A6;\u43A0usMinus;\u40B1\u0100ip\u0EA2\u0EADncareplan\xE5\u069Df;\u6119\u0200;eio\u0EB9\u0EBA\u0EE0\u0EE4\u6ABBcedes\u0200;EST\u0EC8\u0EC9\u0ECF\u0EDA\u627Aqual;\u6AAFlantEqual;\u627Cilde;\u627Eme;\u6033\u0100dp\u0EE9\u0EEEuct;\u620Fortion\u0100;a\u0225\u0EF9l;\u621D\u0100ci\u0F01\u0F06r;\uC000\u{1D4AB};\u43A8\u0200Ufos\u0F11\u0F16\u0F1B\u0F1FOT\u803B"\u4022r;\uC000\u{1D514}pf;\u611Acr;\uC000\u{1D4AC}\u0600BEacefhiorsu\u0F3E\u0F43\u0F47\u0F60\u0F73\u0FA7\u0FAA\u0FAD\u1096\u10A9\u10B4\u10BEarr;\u6910G\u803B\xAE\u40AE\u0180cnr\u0F4E\u0F53\u0F56ute;\u4154g;\u67EBr\u0100;t\u0F5C\u0F5D\u61A0l;\u6916\u0180aey\u0F67\u0F6C\u0F71ron;\u4158dil;\u4156;\u4420\u0100;v\u0F78\u0F79\u611Cerse\u0100EU\u0F82\u0F99\u0100lq\u0F87\u0F8Eement;\u620Builibrium;\u61CBpEquilibrium;\u696Fr\xBB\u0F79o;\u43A1ght\u0400ACDFTUVa\u0FC1\u0FEB\u0FF3\u1022\u1028\u105B\u1087\u03D8\u0100nr\u0FC6\u0FD2gleBracket;\u67E9row\u0180;BL\u0FDC\u0FDD\u0FE1\u6192ar;\u61E5eftArrow;\u61C4eiling;\u6309o\u01F5\u0FF9\0\u1005bleBracket;\u67E7n\u01D4\u100A\0\u1014eeVector;\u695Dector\u0100;B\u101D\u101E\u61C2ar;\u6955loor;\u630B\u0100er\u102D\u1043e\u0180;AV\u1035\u1036\u103C\u62A2rrow;\u61A6ector;\u695Biangle\u0180;BE\u1050\u1051\u1055\u62B3ar;\u69D0qual;\u62B5p\u0180DTV\u1063\u106E\u1078ownVector;\u694FeeVector;\u695Cector\u0100;B\u1082\u1083\u61BEar;\u6954ector\u0100;B\u1091\u1092\u61C0ar;\u6953\u0100pu\u109B\u109Ef;\u611DndImplies;\u6970ightarrow;\u61DB\u0100ch\u10B9\u10BCr;\u611B;\u61B1leDelayed;\u69F4\u0680HOacfhimoqstu\u10E4\u10F1\u10F7\u10FD\u1119\u111E\u1151\u1156\u1161\u1167\u11B5\u11BB\u11BF\u0100Cc\u10E9\u10EEHcy;\u4429y;\u4428FTcy;\u442Ccute;\u415A\u0280;aeiy\u1108\u1109\u110E\u1113\u1117\u6ABCron;\u4160dil;\u415Erc;\u415C;\u4421r;\uC000\u{1D516}ort\u0200DLRU\u112A\u1134\u113E\u1149ownArrow\xBB\u041EeftArrow\xBB\u089AightArrow\xBB\u0FDDpArrow;\u6191gma;\u43A3allCircle;\u6218pf;\uC000\u{1D54A}\u0272\u116D\0\0\u1170t;\u621Aare\u0200;ISU\u117B\u117C\u1189\u11AF\u65A1ntersection;\u6293u\u0100bp\u118F\u119Eset\u0100;E\u1197\u1198\u628Fqual;\u6291erset\u0100;E\u11A8\u11A9\u6290qual;\u6292nion;\u6294cr;\uC000\u{1D4AE}ar;\u62C6\u0200bcmp\u11C8\u11DB\u1209\u120B\u0100;s\u11CD\u11CE\u62D0et\u0100;E\u11CD\u11D5qual;\u6286\u0100ch\u11E0\u1205eeds\u0200;EST\u11ED\u11EE\u11F4\u11FF\u627Bqual;\u6AB0lantEqual;\u627Dilde;\u627FTh\xE1\u0F8C;\u6211\u0180;es\u1212\u1213\u1223\u62D1rset\u0100;E\u121C\u121D\u6283qual;\u6287et\xBB\u1213\u0580HRSacfhiors\u123E\u1244\u1249\u1255\u125E\u1271\u1276\u129F\u12C2\u12C8\u12D1ORN\u803B\xDE\u40DEADE;\u6122\u0100Hc\u124E\u1252cy;\u440By;\u4426\u0100bu\u125A\u125C;\u4009;\u43A4\u0180aey\u1265\u126A\u126Fron;\u4164dil;\u4162;\u4422r;\uC000\u{1D517}\u0100ei\u127B\u1289\u01F2\u1280\0\u1287efore;\u6234a;\u4398\u0100cn\u128E\u1298kSpace;\uC000\u205F\u200ASpace;\u6009lde\u0200;EFT\u12AB\u12AC\u12B2\u12BC\u623Cqual;\u6243ullEqual;\u6245ilde;\u6248pf;\uC000\u{1D54B}ipleDot;\u60DB\u0100ct\u12D6\u12DBr;\uC000\u{1D4AF}rok;\u4166\u0AE1\u12F7\u130E\u131A\u1326\0\u132C\u1331\0\0\0\0\0\u1338\u133D\u1377\u1385\0\u13FF\u1404\u140A\u1410\u0100cr\u12FB\u1301ute\u803B\xDA\u40DAr\u0100;o\u1307\u1308\u619Fcir;\u6949r\u01E3\u1313\0\u1316y;\u440Eve;\u416C\u0100iy\u131E\u1323rc\u803B\xDB\u40DB;\u4423blac;\u4170r;\uC000\u{1D518}rave\u803B\xD9\u40D9acr;\u416A\u0100di\u1341\u1369er\u0100BP\u1348\u135D\u0100ar\u134D\u1350r;\u405Fac\u0100ek\u1357\u1359;\u63DFet;\u63B5arenthesis;\u63DDon\u0100;P\u1370\u1371\u62C3lus;\u628E\u0100gp\u137B\u137Fon;\u4172f;\uC000\u{1D54C}\u0400ADETadps\u1395\u13AE\u13B8\u13C4\u03E8\u13D2\u13D7\u13F3rrow\u0180;BD\u1150\u13A0\u13A4ar;\u6912ownArrow;\u61C5ownArrow;\u6195quilibrium;\u696Eee\u0100;A\u13CB\u13CC\u62A5rrow;\u61A5own\xE1\u03F3er\u0100LR\u13DE\u13E8eftArrow;\u6196ightArrow;\u6197i\u0100;l\u13F9\u13FA\u43D2on;\u43A5ing;\u416Ecr;\uC000\u{1D4B0}ilde;\u4168ml\u803B\xDC\u40DC\u0480Dbcdefosv\u1427\u142C\u1430\u1433\u143E\u1485\u148A\u1490\u1496ash;\u62ABar;\u6AEBy;\u4412ash\u0100;l\u143B\u143C\u62A9;\u6AE6\u0100er\u1443\u1445;\u62C1\u0180bty\u144C\u1450\u147Aar;\u6016\u0100;i\u144F\u1455cal\u0200BLST\u1461\u1465\u146A\u1474ar;\u6223ine;\u407Ceparator;\u6758ilde;\u6240ThinSpace;\u600Ar;\uC000\u{1D519}pf;\uC000\u{1D54D}cr;\uC000\u{1D4B1}dash;\u62AA\u0280cefos\u14A7\u14AC\u14B1\u14B6\u14BCirc;\u4174dge;\u62C0r;\uC000\u{1D51A}pf;\uC000\u{1D54E}cr;\uC000\u{1D4B2}\u0200fios\u14CB\u14D0\u14D2\u14D8r;\uC000\u{1D51B};\u439Epf;\uC000\u{1D54F}cr;\uC000\u{1D4B3}\u0480AIUacfosu\u14F1\u14F5\u14F9\u14FD\u1504\u150F\u1514\u151A\u1520cy;\u442Fcy;\u4407cy;\u442Ecute\u803B\xDD\u40DD\u0100iy\u1509\u150Drc;\u4176;\u442Br;\uC000\u{1D51C}pf;\uC000\u{1D550}cr;\uC000\u{1D4B4}ml;\u4178\u0400Hacdefos\u1535\u1539\u153F\u154B\u154F\u155D\u1560\u1564cy;\u4416cute;\u4179\u0100ay\u1544\u1549ron;\u417D;\u4417ot;\u417B\u01F2\u1554\0\u155BoWidt\xE8\u0AD9a;\u4396r;\u6128pf;\u6124cr;\uC000\u{1D4B5}\u0BE1\u1583\u158A\u1590\0\u15B0\u15B6\u15BF\0\0\0\0\u15C6\u15DB\u15EB\u165F\u166D\0\u1695\u169B\u16B2\u16B9\0\u16BEcute\u803B\xE1\u40E1reve;\u4103\u0300;Ediuy\u159C\u159D\u15A1\u15A3\u15A8\u15AD\u623E;\uC000\u223E\u0333;\u623Frc\u803B\xE2\u40E2te\u80BB\xB4\u0306;\u4430lig\u803B\xE6\u40E6\u0100;r\xB2\u15BA;\uC000\u{1D51E}rave\u803B\xE0\u40E0\u0100ep\u15CA\u15D6\u0100fp\u15CF\u15D4sym;\u6135\xE8\u15D3ha;\u43B1\u0100ap\u15DFc\u0100cl\u15E4\u15E7r;\u4101g;\u6A3F\u0264\u15F0\0\0\u160A\u0280;adsv\u15FA\u15FB\u15FF\u1601\u1607\u6227nd;\u6A55;\u6A5Clope;\u6A58;\u6A5A\u0380;elmrsz\u1618\u1619\u161B\u161E\u163F\u164F\u1659\u6220;\u69A4e\xBB\u1619sd\u0100;a\u1625\u1626\u6221\u0461\u1630\u1632\u1634\u1636\u1638\u163A\u163C\u163E;\u69A8;\u69A9;\u69AA;\u69AB;\u69AC;\u69AD;\u69AE;\u69AFt\u0100;v\u1645\u1646\u621Fb\u0100;d\u164C\u164D\u62BE;\u699D\u0100pt\u1654\u1657h;\u6222\xBB\xB9arr;\u637C\u0100gp\u1663\u1667on;\u4105f;\uC000\u{1D552}\u0380;Eaeiop\u12C1\u167B\u167D\u1682\u1684\u1687\u168A;\u6A70cir;\u6A6F;\u624Ad;\u624Bs;\u4027rox\u0100;e\u12C1\u1692\xF1\u1683ing\u803B\xE5\u40E5\u0180cty\u16A1\u16A6\u16A8r;\uC000\u{1D4B6};\u402Amp\u0100;e\u12C1\u16AF\xF1\u0288ilde\u803B\xE3\u40E3ml\u803B\xE4\u40E4\u0100ci\u16C2\u16C8onin\xF4\u0272nt;\u6A11\u0800Nabcdefiklnoprsu\u16ED\u16F1\u1730\u173C\u1743\u1748\u1778\u177D\u17E0\u17E6\u1839\u1850\u170D\u193D\u1948\u1970ot;\u6AED\u0100cr\u16F6\u171Ek\u0200ceps\u1700\u1705\u170D\u1713ong;\u624Cpsilon;\u43F6rime;\u6035im\u0100;e\u171A\u171B\u623Dq;\u62CD\u0176\u1722\u1726ee;\u62BDed\u0100;g\u172C\u172D\u6305e\xBB\u172Drk\u0100;t\u135C\u1737brk;\u63B6\u0100oy\u1701\u1741;\u4431quo;\u601E\u0280cmprt\u1753\u175B\u1761\u1764\u1768aus\u0100;e\u010A\u0109ptyv;\u69B0s\xE9\u170Cno\xF5\u0113\u0180ahw\u176F\u1771\u1773;\u43B2;\u6136een;\u626Cr;\uC000\u{1D51F}g\u0380costuvw\u178D\u179D\u17B3\u17C1\u17D5\u17DB\u17DE\u0180aiu\u1794\u1796\u179A\xF0\u0760rc;\u65EFp\xBB\u1371\u0180dpt\u17A4\u17A8\u17ADot;\u6A00lus;\u6A01imes;\u6A02\u0271\u17B9\0\0\u17BEcup;\u6A06ar;\u6605riangle\u0100du\u17CD\u17D2own;\u65BDp;\u65B3plus;\u6A04e\xE5\u1444\xE5\u14ADarow;\u690D\u0180ako\u17ED\u1826\u1835\u0100cn\u17F2\u1823k\u0180lst\u17FA\u05AB\u1802ozenge;\u69EBriangle\u0200;dlr\u1812\u1813\u1818\u181D\u65B4own;\u65BEeft;\u65C2ight;\u65B8k;\u6423\u01B1\u182B\0\u1833\u01B2\u182F\0\u1831;\u6592;\u65914;\u6593ck;\u6588\u0100eo\u183E\u184D\u0100;q\u1843\u1846\uC000=\u20E5uiv;\uC000\u2261\u20E5t;\u6310\u0200ptwx\u1859\u185E\u1867\u186Cf;\uC000\u{1D553}\u0100;t\u13CB\u1863om\xBB\u13CCtie;\u62C8\u0600DHUVbdhmptuv\u1885\u1896\u18AA\u18BB\u18D7\u18DB\u18EC\u18FF\u1905\u190A\u1910\u1921\u0200LRlr\u188E\u1890\u1892\u1894;\u6557;\u6554;\u6556;\u6553\u0280;DUdu\u18A1\u18A2\u18A4\u18A6\u18A8\u6550;\u6566;\u6569;\u6564;\u6567\u0200LRlr\u18B3\u18B5\u18B7\u18B9;\u655D;\u655A;\u655C;\u6559\u0380;HLRhlr\u18CA\u18CB\u18CD\u18CF\u18D1\u18D3\u18D5\u6551;\u656C;\u6563;\u6560;\u656B;\u6562;\u655Fox;\u69C9\u0200LRlr\u18E4\u18E6\u18E8\u18EA;\u6555;\u6552;\u6510;\u650C\u0280;DUdu\u06BD\u18F7\u18F9\u18FB\u18FD;\u6565;\u6568;\u652C;\u6534inus;\u629Flus;\u629Eimes;\u62A0\u0200LRlr\u1919\u191B\u191D\u191F;\u655B;\u6558;\u6518;\u6514\u0380;HLRhlr\u1930\u1931\u1933\u1935\u1937\u1939\u193B\u6502;\u656A;\u6561;\u655E;\u653C;\u6524;\u651C\u0100ev\u0123\u1942bar\u803B\xA6\u40A6\u0200ceio\u1951\u1956\u195A\u1960r;\uC000\u{1D4B7}mi;\u604Fm\u0100;e\u171A\u171Cl\u0180;bh\u1968\u1969\u196B\u405C;\u69C5sub;\u67C8\u016C\u1974\u197El\u0100;e\u1979\u197A\u6022t\xBB\u197Ap\u0180;Ee\u012F\u1985\u1987;\u6AAE\u0100;q\u06DC\u06DB\u0CE1\u19A7\0\u19E8\u1A11\u1A15\u1A32\0\u1A37\u1A50\0\0\u1AB4\0\0\u1AC1\0\0\u1B21\u1B2E\u1B4D\u1B52\0\u1BFD\0\u1C0C\u0180cpr\u19AD\u19B2\u19DDute;\u4107\u0300;abcds\u19BF\u19C0\u19C4\u19CA\u19D5\u19D9\u6229nd;\u6A44rcup;\u6A49\u0100au\u19CF\u19D2p;\u6A4Bp;\u6A47ot;\u6A40;\uC000\u2229\uFE00\u0100eo\u19E2\u19E5t;\u6041\xEE\u0693\u0200aeiu\u19F0\u19FB\u1A01\u1A05\u01F0\u19F5\0\u19F8s;\u6A4Don;\u410Ddil\u803B\xE7\u40E7rc;\u4109ps\u0100;s\u1A0C\u1A0D\u6A4Cm;\u6A50ot;\u410B\u0180dmn\u1A1B\u1A20\u1A26il\u80BB\xB8\u01ADptyv;\u69B2t\u8100\xA2;e\u1A2D\u1A2E\u40A2r\xE4\u01B2r;\uC000\u{1D520}\u0180cei\u1A3D\u1A40\u1A4Dy;\u4447ck\u0100;m\u1A47\u1A48\u6713ark\xBB\u1A48;\u43C7r\u0380;Ecefms\u1A5F\u1A60\u1A62\u1A6B\u1AA4\u1AAA\u1AAE\u65CB;\u69C3\u0180;el\u1A69\u1A6A\u1A6D\u42C6q;\u6257e\u0261\u1A74\0\0\u1A88rrow\u0100lr\u1A7C\u1A81eft;\u61BAight;\u61BB\u0280RSacd\u1A92\u1A94\u1A96\u1A9A\u1A9F\xBB\u0F47;\u64C8st;\u629Birc;\u629Aash;\u629Dnint;\u6A10id;\u6AEFcir;\u69C2ubs\u0100;u\u1ABB\u1ABC\u6663it\xBB\u1ABC\u02EC\u1AC7\u1AD4\u1AFA\0\u1B0Aon\u0100;e\u1ACD\u1ACE\u403A\u0100;q\xC7\xC6\u026D\u1AD9\0\0\u1AE2a\u0100;t\u1ADE\u1ADF\u402C;\u4040\u0180;fl\u1AE8\u1AE9\u1AEB\u6201\xEE\u1160e\u0100mx\u1AF1\u1AF6ent\xBB\u1AE9e\xF3\u024D\u01E7\u1AFE\0\u1B07\u0100;d\u12BB\u1B02ot;\u6A6Dn\xF4\u0246\u0180fry\u1B10\u1B14\u1B17;\uC000\u{1D554}o\xE4\u0254\u8100\xA9;s\u0155\u1B1Dr;\u6117\u0100ao\u1B25\u1B29rr;\u61B5ss;\u6717\u0100cu\u1B32\u1B37r;\uC000\u{1D4B8}\u0100bp\u1B3C\u1B44\u0100;e\u1B41\u1B42\u6ACF;\u6AD1\u0100;e\u1B49\u1B4A\u6AD0;\u6AD2dot;\u62EF\u0380delprvw\u1B60\u1B6C\u1B77\u1B82\u1BAC\u1BD4\u1BF9arr\u0100lr\u1B68\u1B6A;\u6938;\u6935\u0270\u1B72\0\0\u1B75r;\u62DEc;\u62DFarr\u0100;p\u1B7F\u1B80\u61B6;\u693D\u0300;bcdos\u1B8F\u1B90\u1B96\u1BA1\u1BA5\u1BA8\u622Arcap;\u6A48\u0100au\u1B9B\u1B9Ep;\u6A46p;\u6A4Aot;\u628Dr;\u6A45;\uC000\u222A\uFE00\u0200alrv\u1BB5\u1BBF\u1BDE\u1BE3rr\u0100;m\u1BBC\u1BBD\u61B7;\u693Cy\u0180evw\u1BC7\u1BD4\u1BD8q\u0270\u1BCE\0\0\u1BD2re\xE3\u1B73u\xE3\u1B75ee;\u62CEedge;\u62CFen\u803B\xA4\u40A4earrow\u0100lr\u1BEE\u1BF3eft\xBB\u1B80ight\xBB\u1BBDe\xE4\u1BDD\u0100ci\u1C01\u1C07onin\xF4\u01F7nt;\u6231lcty;\u632D\u0980AHabcdefhijlorstuwz\u1C38\u1C3B\u1C3F\u1C5D\u1C69\u1C75\u1C8A\u1C9E\u1CAC\u1CB7\u1CFB\u1CFF\u1D0D\u1D7B\u1D91\u1DAB\u1DBB\u1DC6\u1DCDr\xF2\u0381ar;\u6965\u0200glrs\u1C48\u1C4D\u1C52\u1C54ger;\u6020eth;\u6138\xF2\u1133h\u0100;v\u1C5A\u1C5B\u6010\xBB\u090A\u016B\u1C61\u1C67arow;\u690Fa\xE3\u0315\u0100ay\u1C6E\u1C73ron;\u410F;\u4434\u0180;ao\u0332\u1C7C\u1C84\u0100gr\u02BF\u1C81r;\u61CAtseq;\u6A77\u0180glm\u1C91\u1C94\u1C98\u803B\xB0\u40B0ta;\u43B4ptyv;\u69B1\u0100ir\u1CA3\u1CA8sht;\u697F;\uC000\u{1D521}ar\u0100lr\u1CB3\u1CB5\xBB\u08DC\xBB\u101E\u0280aegsv\u1CC2\u0378\u1CD6\u1CDC\u1CE0m\u0180;os\u0326\u1CCA\u1CD4nd\u0100;s\u0326\u1CD1uit;\u6666amma;\u43DDin;\u62F2\u0180;io\u1CE7\u1CE8\u1CF8\u40F7de\u8100\xF7;o\u1CE7\u1CF0ntimes;\u62C7n\xF8\u1CF7cy;\u4452c\u026F\u1D06\0\0\u1D0Arn;\u631Eop;\u630D\u0280lptuw\u1D18\u1D1D\u1D22\u1D49\u1D55lar;\u4024f;\uC000\u{1D555}\u0280;emps\u030B\u1D2D\u1D37\u1D3D\u1D42q\u0100;d\u0352\u1D33ot;\u6251inus;\u6238lus;\u6214quare;\u62A1blebarwedg\xE5\xFAn\u0180adh\u112E\u1D5D\u1D67ownarrow\xF3\u1C83arpoon\u0100lr\u1D72\u1D76ef\xF4\u1CB4igh\xF4\u1CB6\u0162\u1D7F\u1D85karo\xF7\u0F42\u026F\u1D8A\0\0\u1D8Ern;\u631Fop;\u630C\u0180cot\u1D98\u1DA3\u1DA6\u0100ry\u1D9D\u1DA1;\uC000\u{1D4B9};\u4455l;\u69F6rok;\u4111\u0100dr\u1DB0\u1DB4ot;\u62F1i\u0100;f\u1DBA\u1816\u65BF\u0100ah\u1DC0\u1DC3r\xF2\u0429a\xF2\u0FA6angle;\u69A6\u0100ci\u1DD2\u1DD5y;\u445Fgrarr;\u67FF\u0900Dacdefglmnopqrstux\u1E01\u1E09\u1E19\u1E38\u0578\u1E3C\u1E49\u1E61\u1E7E\u1EA5\u1EAF\u1EBD\u1EE1\u1F2A\u1F37\u1F44\u1F4E\u1F5A\u0100Do\u1E06\u1D34o\xF4\u1C89\u0100cs\u1E0E\u1E14ute\u803B\xE9\u40E9ter;\u6A6E\u0200aioy\u1E22\u1E27\u1E31\u1E36ron;\u411Br\u0100;c\u1E2D\u1E2E\u6256\u803B\xEA\u40EAlon;\u6255;\u444Dot;\u4117\u0100Dr\u1E41\u1E45ot;\u6252;\uC000\u{1D522}\u0180;rs\u1E50\u1E51\u1E57\u6A9Aave\u803B\xE8\u40E8\u0100;d\u1E5C\u1E5D\u6A96ot;\u6A98\u0200;ils\u1E6A\u1E6B\u1E72\u1E74\u6A99nters;\u63E7;\u6113\u0100;d\u1E79\u1E7A\u6A95ot;\u6A97\u0180aps\u1E85\u1E89\u1E97cr;\u4113ty\u0180;sv\u1E92\u1E93\u1E95\u6205et\xBB\u1E93p\u01001;\u1E9D\u1EA4\u0133\u1EA1\u1EA3;\u6004;\u6005\u6003\u0100gs\u1EAA\u1EAC;\u414Bp;\u6002\u0100gp\u1EB4\u1EB8on;\u4119f;\uC000\u{1D556}\u0180als\u1EC4\u1ECE\u1ED2r\u0100;s\u1ECA\u1ECB\u62D5l;\u69E3us;\u6A71i\u0180;lv\u1EDA\u1EDB\u1EDF\u43B5on\xBB\u1EDB;\u43F5\u0200csuv\u1EEA\u1EF3\u1F0B\u1F23\u0100io\u1EEF\u1E31rc\xBB\u1E2E\u0269\u1EF9\0\0\u1EFB\xED\u0548ant\u0100gl\u1F02\u1F06tr\xBB\u1E5Dess\xBB\u1E7A\u0180aei\u1F12\u1F16\u1F1Als;\u403Dst;\u625Fv\u0100;D\u0235\u1F20D;\u6A78parsl;\u69E5\u0100Da\u1F2F\u1F33ot;\u6253rr;\u6971\u0180cdi\u1F3E\u1F41\u1EF8r;\u612Fo\xF4\u0352\u0100ah\u1F49\u1F4B;\u43B7\u803B\xF0\u40F0\u0100mr\u1F53\u1F57l\u803B\xEB\u40EBo;\u60AC\u0180cip\u1F61\u1F64\u1F67l;\u4021s\xF4\u056E\u0100eo\u1F6C\u1F74ctatio\xEE\u0559nential\xE5\u0579\u09E1\u1F92\0\u1F9E\0\u1FA1\u1FA7\0\0\u1FC6\u1FCC\0\u1FD3\0\u1FE6\u1FEA\u2000\0\u2008\u205Allingdotse\xF1\u1E44y;\u4444male;\u6640\u0180ilr\u1FAD\u1FB3\u1FC1lig;\u8000\uFB03\u0269\u1FB9\0\0\u1FBDg;\u8000\uFB00ig;\u8000\uFB04;\uC000\u{1D523}lig;\u8000\uFB01lig;\uC000fj\u0180alt\u1FD9\u1FDC\u1FE1t;\u666Dig;\u8000\uFB02ns;\u65B1of;\u4192\u01F0\u1FEE\0\u1FF3f;\uC000\u{1D557}\u0100ak\u05BF\u1FF7\u0100;v\u1FFC\u1FFD\u62D4;\u6AD9artint;\u6A0D\u0100ao\u200C\u2055\u0100cs\u2011\u2052\u03B1\u201A\u2030\u2038\u2045\u2048\0\u2050\u03B2\u2022\u2025\u2027\u202A\u202C\0\u202E\u803B\xBD\u40BD;\u6153\u803B\xBC\u40BC;\u6155;\u6159;\u615B\u01B3\u2034\0\u2036;\u6154;\u6156\u02B4\u203E\u2041\0\0\u2043\u803B\xBE\u40BE;\u6157;\u615C5;\u6158\u01B6\u204C\0\u204E;\u615A;\u615D8;\u615El;\u6044wn;\u6322cr;\uC000\u{1D4BB}\u0880Eabcdefgijlnorstv\u2082\u2089\u209F\u20A5\u20B0\u20B4\u20F0\u20F5\u20FA\u20FF\u2103\u2112\u2138\u0317\u213E\u2152\u219E\u0100;l\u064D\u2087;\u6A8C\u0180cmp\u2090\u2095\u209Dute;\u41F5ma\u0100;d\u209C\u1CDA\u43B3;\u6A86reve;\u411F\u0100iy\u20AA\u20AErc;\u411D;\u4433ot;\u4121\u0200;lqs\u063E\u0642\u20BD\u20C9\u0180;qs\u063E\u064C\u20C4lan\xF4\u0665\u0200;cdl\u0665\u20D2\u20D5\u20E5c;\u6AA9ot\u0100;o\u20DC\u20DD\u6A80\u0100;l\u20E2\u20E3\u6A82;\u6A84\u0100;e\u20EA\u20ED\uC000\u22DB\uFE00s;\u6A94r;\uC000\u{1D524}\u0100;g\u0673\u061Bmel;\u6137cy;\u4453\u0200;Eaj\u065A\u210C\u210E\u2110;\u6A92;\u6AA5;\u6AA4\u0200Eaes\u211B\u211D\u2129\u2134;\u6269p\u0100;p\u2123\u2124\u6A8Arox\xBB\u2124\u0100;q\u212E\u212F\u6A88\u0100;q\u212E\u211Bim;\u62E7pf;\uC000\u{1D558}\u0100ci\u2143\u2146r;\u610Am\u0180;el\u066B\u214E\u2150;\u6A8E;\u6A90\u8300>;cdlqr\u05EE\u2160\u216A\u216E\u2173\u2179\u0100ci\u2165\u2167;\u6AA7r;\u6A7Aot;\u62D7Par;\u6995uest;\u6A7C\u0280adels\u2184\u216A\u2190\u0656\u219B\u01F0\u2189\0\u218Epro\xF8\u209Er;\u6978q\u0100lq\u063F\u2196les\xF3\u2088i\xED\u066B\u0100en\u21A3\u21ADrtneqq;\uC000\u2269\uFE00\xC5\u21AA\u0500Aabcefkosy\u21C4\u21C7\u21F1\u21F5\u21FA\u2218\u221D\u222F\u2268\u227Dr\xF2\u03A0\u0200ilmr\u21D0\u21D4\u21D7\u21DBrs\xF0\u1484f\xBB\u2024il\xF4\u06A9\u0100dr\u21E0\u21E4cy;\u444A\u0180;cw\u08F4\u21EB\u21EFir;\u6948;\u61ADar;\u610Firc;\u4125\u0180alr\u2201\u220E\u2213rts\u0100;u\u2209\u220A\u6665it\xBB\u220Alip;\u6026con;\u62B9r;\uC000\u{1D525}s\u0100ew\u2223\u2229arow;\u6925arow;\u6926\u0280amopr\u223A\u223E\u2243\u225E\u2263rr;\u61FFtht;\u623Bk\u0100lr\u2249\u2253eftarrow;\u61A9ightarrow;\u61AAf;\uC000\u{1D559}bar;\u6015\u0180clt\u226F\u2274\u2278r;\uC000\u{1D4BD}as\xE8\u21F4rok;\u4127\u0100bp\u2282\u2287ull;\u6043hen\xBB\u1C5B\u0AE1\u22A3\0\u22AA\0\u22B8\u22C5\u22CE\0\u22D5\u22F3\0\0\u22F8\u2322\u2367\u2362\u237F\0\u2386\u23AA\u23B4cute\u803B\xED\u40ED\u0180;iy\u0771\u22B0\u22B5rc\u803B\xEE\u40EE;\u4438\u0100cx\u22BC\u22BFy;\u4435cl\u803B\xA1\u40A1\u0100fr\u039F\u22C9;\uC000\u{1D526}rave\u803B\xEC\u40EC\u0200;ino\u073E\u22DD\u22E9\u22EE\u0100in\u22E2\u22E6nt;\u6A0Ct;\u622Dfin;\u69DCta;\u6129lig;\u4133\u0180aop\u22FE\u231A\u231D\u0180cgt\u2305\u2308\u2317r;\u412B\u0180elp\u071F\u230F\u2313in\xE5\u078Ear\xF4\u0720h;\u4131f;\u62B7ed;\u41B5\u0280;cfot\u04F4\u232C\u2331\u233D\u2341are;\u6105in\u0100;t\u2338\u2339\u621Eie;\u69DDdo\xF4\u2319\u0280;celp\u0757\u234C\u2350\u235B\u2361al;\u62BA\u0100gr\u2355\u2359er\xF3\u1563\xE3\u234Darhk;\u6A17rod;\u6A3C\u0200cgpt\u236F\u2372\u2376\u237By;\u4451on;\u412Ff;\uC000\u{1D55A}a;\u43B9uest\u803B\xBF\u40BF\u0100ci\u238A\u238Fr;\uC000\u{1D4BE}n\u0280;Edsv\u04F4\u239B\u239D\u23A1\u04F3;\u62F9ot;\u62F5\u0100;v\u23A6\u23A7\u62F4;\u62F3\u0100;i\u0777\u23AElde;\u4129\u01EB\u23B8\0\u23BCcy;\u4456l\u803B\xEF\u40EF\u0300cfmosu\u23CC\u23D7\u23DC\u23E1\u23E7\u23F5\u0100iy\u23D1\u23D5rc;\u4135;\u4439r;\uC000\u{1D527}ath;\u4237pf;\uC000\u{1D55B}\u01E3\u23EC\0\u23F1r;\uC000\u{1D4BF}rcy;\u4458kcy;\u4454\u0400acfghjos\u240B\u2416\u2422\u2427\u242D\u2431\u2435\u243Bppa\u0100;v\u2413\u2414\u43BA;\u43F0\u0100ey\u241B\u2420dil;\u4137;\u443Ar;\uC000\u{1D528}reen;\u4138cy;\u4445cy;\u445Cpf;\uC000\u{1D55C}cr;\uC000\u{1D4C0}\u0B80ABEHabcdefghjlmnoprstuv\u2470\u2481\u2486\u248D\u2491\u250E\u253D\u255A\u2580\u264E\u265E\u2665\u2679\u267D\u269A\u26B2\u26D8\u275D\u2768\u278B\u27C0\u2801\u2812\u0180art\u2477\u247A\u247Cr\xF2\u09C6\xF2\u0395ail;\u691Barr;\u690E\u0100;g\u0994\u248B;\u6A8Bar;\u6962\u0963\u24A5\0\u24AA\0\u24B1\0\0\0\0\0\u24B5\u24BA\0\u24C6\u24C8\u24CD\0\u24F9ute;\u413Amptyv;\u69B4ra\xEE\u084Cbda;\u43BBg\u0180;dl\u088E\u24C1\u24C3;\u6991\xE5\u088E;\u6A85uo\u803B\xAB\u40ABr\u0400;bfhlpst\u0899\u24DE\u24E6\u24E9\u24EB\u24EE\u24F1\u24F5\u0100;f\u089D\u24E3s;\u691Fs;\u691D\xEB\u2252p;\u61ABl;\u6939im;\u6973l;\u61A2\u0180;ae\u24FF\u2500\u2504\u6AABil;\u6919\u0100;s\u2509\u250A\u6AAD;\uC000\u2AAD\uFE00\u0180abr\u2515\u2519\u251Drr;\u690Crk;\u6772\u0100ak\u2522\u252Cc\u0100ek\u2528\u252A;\u407B;\u405B\u0100es\u2531\u2533;\u698Bl\u0100du\u2539\u253B;\u698F;\u698D\u0200aeuy\u2546\u254B\u2556\u2558ron;\u413E\u0100di\u2550\u2554il;\u413C\xEC\u08B0\xE2\u2529;\u443B\u0200cqrs\u2563\u2566\u256D\u257Da;\u6936uo\u0100;r\u0E19\u1746\u0100du\u2572\u2577har;\u6967shar;\u694Bh;\u61B2\u0280;fgqs\u258B\u258C\u0989\u25F3\u25FF\u6264t\u0280ahlrt\u2598\u25A4\u25B7\u25C2\u25E8rrow\u0100;t\u0899\u25A1a\xE9\u24F6arpoon\u0100du\u25AF\u25B4own\xBB\u045Ap\xBB\u0966eftarrows;\u61C7ight\u0180ahs\u25CD\u25D6\u25DErrow\u0100;s\u08F4\u08A7arpoon\xF3\u0F98quigarro\xF7\u21F0hreetimes;\u62CB\u0180;qs\u258B\u0993\u25FAlan\xF4\u09AC\u0280;cdgs\u09AC\u260A\u260D\u261D\u2628c;\u6AA8ot\u0100;o\u2614\u2615\u6A7F\u0100;r\u261A\u261B\u6A81;\u6A83\u0100;e\u2622\u2625\uC000\u22DA\uFE00s;\u6A93\u0280adegs\u2633\u2639\u263D\u2649\u264Bppro\xF8\u24C6ot;\u62D6q\u0100gq\u2643\u2645\xF4\u0989gt\xF2\u248C\xF4\u099Bi\xED\u09B2\u0180ilr\u2655\u08E1\u265Asht;\u697C;\uC000\u{1D529}\u0100;E\u099C\u2663;\u6A91\u0161\u2669\u2676r\u0100du\u25B2\u266E\u0100;l\u0965\u2673;\u696Alk;\u6584cy;\u4459\u0280;acht\u0A48\u2688\u268B\u2691\u2696r\xF2\u25C1orne\xF2\u1D08ard;\u696Bri;\u65FA\u0100io\u269F\u26A4dot;\u4140ust\u0100;a\u26AC\u26AD\u63B0che\xBB\u26AD\u0200Eaes\u26BB\u26BD\u26C9\u26D4;\u6268p\u0100;p\u26C3\u26C4\u6A89rox\xBB\u26C4\u0100;q\u26CE\u26CF\u6A87\u0100;q\u26CE\u26BBim;\u62E6\u0400abnoptwz\u26E9\u26F4\u26F7\u271A\u272F\u2741\u2747\u2750\u0100nr\u26EE\u26F1g;\u67ECr;\u61FDr\xEB\u08C1g\u0180lmr\u26FF\u270D\u2714eft\u0100ar\u09E6\u2707ight\xE1\u09F2apsto;\u67FCight\xE1\u09FDparrow\u0100lr\u2725\u2729ef\xF4\u24EDight;\u61AC\u0180afl\u2736\u2739\u273Dr;\u6985;\uC000\u{1D55D}us;\u6A2Dimes;\u6A34\u0161\u274B\u274Fst;\u6217\xE1\u134E\u0180;ef\u2757\u2758\u1800\u65CAnge\xBB\u2758ar\u0100;l\u2764\u2765\u4028t;\u6993\u0280achmt\u2773\u2776\u277C\u2785\u2787r\xF2\u08A8orne\xF2\u1D8Car\u0100;d\u0F98\u2783;\u696D;\u600Eri;\u62BF\u0300achiqt\u2798\u279D\u0A40\u27A2\u27AE\u27BBquo;\u6039r;\uC000\u{1D4C1}m\u0180;eg\u09B2\u27AA\u27AC;\u6A8D;\u6A8F\u0100bu\u252A\u27B3o\u0100;r\u0E1F\u27B9;\u601Arok;\u4142\u8400<;cdhilqr\u082B\u27D2\u2639\u27DC\u27E0\u27E5\u27EA\u27F0\u0100ci\u27D7\u27D9;\u6AA6r;\u6A79re\xE5\u25F2mes;\u62C9arr;\u6976uest;\u6A7B\u0100Pi\u27F5\u27F9ar;\u6996\u0180;ef\u2800\u092D\u181B\u65C3r\u0100du\u2807\u280Dshar;\u694Ahar;\u6966\u0100en\u2817\u2821rtneqq;\uC000\u2268\uFE00\xC5\u281E\u0700Dacdefhilnopsu\u2840\u2845\u2882\u288E\u2893\u28A0\u28A5\u28A8\u28DA\u28E2\u28E4\u0A83\u28F3\u2902Dot;\u623A\u0200clpr\u284E\u2852\u2863\u287Dr\u803B\xAF\u40AF\u0100et\u2857\u2859;\u6642\u0100;e\u285E\u285F\u6720se\xBB\u285F\u0100;s\u103B\u2868to\u0200;dlu\u103B\u2873\u2877\u287Bow\xEE\u048Cef\xF4\u090F\xF0\u13D1ker;\u65AE\u0100oy\u2887\u288Cmma;\u6A29;\u443Cash;\u6014asuredangle\xBB\u1626r;\uC000\u{1D52A}o;\u6127\u0180cdn\u28AF\u28B4\u28C9ro\u803B\xB5\u40B5\u0200;acd\u1464\u28BD\u28C0\u28C4s\xF4\u16A7ir;\u6AF0ot\u80BB\xB7\u01B5us\u0180;bd\u28D2\u1903\u28D3\u6212\u0100;u\u1D3C\u28D8;\u6A2A\u0163\u28DE\u28E1p;\u6ADB\xF2\u2212\xF0\u0A81\u0100dp\u28E9\u28EEels;\u62A7f;\uC000\u{1D55E}\u0100ct\u28F8\u28FDr;\uC000\u{1D4C2}pos\xBB\u159D\u0180;lm\u2909\u290A\u290D\u43BCtimap;\u62B8\u0C00GLRVabcdefghijlmoprstuvw\u2942\u2953\u297E\u2989\u2998\u29DA\u29E9\u2A15\u2A1A\u2A58\u2A5D\u2A83\u2A95\u2AA4\u2AA8\u2B04\u2B07\u2B44\u2B7F\u2BAE\u2C34\u2C67\u2C7C\u2CE9\u0100gt\u2947\u294B;\uC000\u22D9\u0338\u0100;v\u2950\u0BCF\uC000\u226B\u20D2\u0180elt\u295A\u2972\u2976ft\u0100ar\u2961\u2967rrow;\u61CDightarrow;\u61CE;\uC000\u22D8\u0338\u0100;v\u297B\u0C47\uC000\u226A\u20D2ightarrow;\u61CF\u0100Dd\u298E\u2993ash;\u62AFash;\u62AE\u0280bcnpt\u29A3\u29A7\u29AC\u29B1\u29CCla\xBB\u02DEute;\u4144g;\uC000\u2220\u20D2\u0280;Eiop\u0D84\u29BC\u29C0\u29C5\u29C8;\uC000\u2A70\u0338d;\uC000\u224B\u0338s;\u4149ro\xF8\u0D84ur\u0100;a\u29D3\u29D4\u666El\u0100;s\u29D3\u0B38\u01F3\u29DF\0\u29E3p\u80BB\xA0\u0B37mp\u0100;e\u0BF9\u0C00\u0280aeouy\u29F4\u29FE\u2A03\u2A10\u2A13\u01F0\u29F9\0\u29FB;\u6A43on;\u4148dil;\u4146ng\u0100;d\u0D7E\u2A0Aot;\uC000\u2A6D\u0338p;\u6A42;\u443Dash;\u6013\u0380;Aadqsx\u0B92\u2A29\u2A2D\u2A3B\u2A41\u2A45\u2A50rr;\u61D7r\u0100hr\u2A33\u2A36k;\u6924\u0100;o\u13F2\u13F0ot;\uC000\u2250\u0338ui\xF6\u0B63\u0100ei\u2A4A\u2A4Ear;\u6928\xED\u0B98ist\u0100;s\u0BA0\u0B9Fr;\uC000\u{1D52B}\u0200Eest\u0BC5\u2A66\u2A79\u2A7C\u0180;qs\u0BBC\u2A6D\u0BE1\u0180;qs\u0BBC\u0BC5\u2A74lan\xF4\u0BE2i\xED\u0BEA\u0100;r\u0BB6\u2A81\xBB\u0BB7\u0180Aap\u2A8A\u2A8D\u2A91r\xF2\u2971rr;\u61AEar;\u6AF2\u0180;sv\u0F8D\u2A9C\u0F8C\u0100;d\u2AA1\u2AA2\u62FC;\u62FAcy;\u445A\u0380AEadest\u2AB7\u2ABA\u2ABE\u2AC2\u2AC5\u2AF6\u2AF9r\xF2\u2966;\uC000\u2266\u0338rr;\u619Ar;\u6025\u0200;fqs\u0C3B\u2ACE\u2AE3\u2AEFt\u0100ar\u2AD4\u2AD9rro\xF7\u2AC1ightarro\xF7\u2A90\u0180;qs\u0C3B\u2ABA\u2AEAlan\xF4\u0C55\u0100;s\u0C55\u2AF4\xBB\u0C36i\xED\u0C5D\u0100;r\u0C35\u2AFEi\u0100;e\u0C1A\u0C25i\xE4\u0D90\u0100pt\u2B0C\u2B11f;\uC000\u{1D55F}\u8180\xAC;in\u2B19\u2B1A\u2B36\u40ACn\u0200;Edv\u0B89\u2B24\u2B28\u2B2E;\uC000\u22F9\u0338ot;\uC000\u22F5\u0338\u01E1\u0B89\u2B33\u2B35;\u62F7;\u62F6i\u0100;v\u0CB8\u2B3C\u01E1\u0CB8\u2B41\u2B43;\u62FE;\u62FD\u0180aor\u2B4B\u2B63\u2B69r\u0200;ast\u0B7B\u2B55\u2B5A\u2B5Flle\xEC\u0B7Bl;\uC000\u2AFD\u20E5;\uC000\u2202\u0338lint;\u6A14\u0180;ce\u0C92\u2B70\u2B73u\xE5\u0CA5\u0100;c\u0C98\u2B78\u0100;e\u0C92\u2B7D\xF1\u0C98\u0200Aait\u2B88\u2B8B\u2B9D\u2BA7r\xF2\u2988rr\u0180;cw\u2B94\u2B95\u2B99\u619B;\uC000\u2933\u0338;\uC000\u219D\u0338ghtarrow\xBB\u2B95ri\u0100;e\u0CCB\u0CD6\u0380chimpqu\u2BBD\u2BCD\u2BD9\u2B04\u0B78\u2BE4\u2BEF\u0200;cer\u0D32\u2BC6\u0D37\u2BC9u\xE5\u0D45;\uC000\u{1D4C3}ort\u026D\u2B05\0\0\u2BD6ar\xE1\u2B56m\u0100;e\u0D6E\u2BDF\u0100;q\u0D74\u0D73su\u0100bp\u2BEB\u2BED\xE5\u0CF8\xE5\u0D0B\u0180bcp\u2BF6\u2C11\u2C19\u0200;Ees\u2BFF\u2C00\u0D22\u2C04\u6284;\uC000\u2AC5\u0338et\u0100;e\u0D1B\u2C0Bq\u0100;q\u0D23\u2C00c\u0100;e\u0D32\u2C17\xF1\u0D38\u0200;Ees\u2C22\u2C23\u0D5F\u2C27\u6285;\uC000\u2AC6\u0338et\u0100;e\u0D58\u2C2Eq\u0100;q\u0D60\u2C23\u0200gilr\u2C3D\u2C3F\u2C45\u2C47\xEC\u0BD7lde\u803B\xF1\u40F1\xE7\u0C43iangle\u0100lr\u2C52\u2C5Ceft\u0100;e\u0C1A\u2C5A\xF1\u0C26ight\u0100;e\u0CCB\u2C65\xF1\u0CD7\u0100;m\u2C6C\u2C6D\u43BD\u0180;es\u2C74\u2C75\u2C79\u4023ro;\u6116p;\u6007\u0480DHadgilrs\u2C8F\u2C94\u2C99\u2C9E\u2CA3\u2CB0\u2CB6\u2CD3\u2CE3ash;\u62ADarr;\u6904p;\uC000\u224D\u20D2ash;\u62AC\u0100et\u2CA8\u2CAC;\uC000\u2265\u20D2;\uC000>\u20D2nfin;\u69DE\u0180Aet\u2CBD\u2CC1\u2CC5rr;\u6902;\uC000\u2264\u20D2\u0100;r\u2CCA\u2CCD\uC000<\u20D2ie;\uC000\u22B4\u20D2\u0100At\u2CD8\u2CDCrr;\u6903rie;\uC000\u22B5\u20D2im;\uC000\u223C\u20D2\u0180Aan\u2CF0\u2CF4\u2D02rr;\u61D6r\u0100hr\u2CFA\u2CFDk;\u6923\u0100;o\u13E7\u13E5ear;\u6927\u1253\u1A95\0\0\0\0\0\0\0\0\0\0\0\0\0\u2D2D\0\u2D38\u2D48\u2D60\u2D65\u2D72\u2D84\u1B07\0\0\u2D8D\u2DAB\0\u2DC8\u2DCE\0\u2DDC\u2E19\u2E2B\u2E3E\u2E43\u0100cs\u2D31\u1A97ute\u803B\xF3\u40F3\u0100iy\u2D3C\u2D45r\u0100;c\u1A9E\u2D42\u803B\xF4\u40F4;\u443E\u0280abios\u1AA0\u2D52\u2D57\u01C8\u2D5Alac;\u4151v;\u6A38old;\u69BClig;\u4153\u0100cr\u2D69\u2D6Dir;\u69BF;\uC000\u{1D52C}\u036F\u2D79\0\0\u2D7C\0\u2D82n;\u42DBave\u803B\xF2\u40F2;\u69C1\u0100bm\u2D88\u0DF4ar;\u69B5\u0200acit\u2D95\u2D98\u2DA5\u2DA8r\xF2\u1A80\u0100ir\u2D9D\u2DA0r;\u69BEoss;\u69BBn\xE5\u0E52;\u69C0\u0180aei\u2DB1\u2DB5\u2DB9cr;\u414Dga;\u43C9\u0180cdn\u2DC0\u2DC5\u01CDron;\u43BF;\u69B6pf;\uC000\u{1D560}\u0180ael\u2DD4\u2DD7\u01D2r;\u69B7rp;\u69B9\u0380;adiosv\u2DEA\u2DEB\u2DEE\u2E08\u2E0D\u2E10\u2E16\u6228r\xF2\u1A86\u0200;efm\u2DF7\u2DF8\u2E02\u2E05\u6A5Dr\u0100;o\u2DFE\u2DFF\u6134f\xBB\u2DFF\u803B\xAA\u40AA\u803B\xBA\u40BAgof;\u62B6r;\u6A56lope;\u6A57;\u6A5B\u0180clo\u2E1F\u2E21\u2E27\xF2\u2E01ash\u803B\xF8\u40F8l;\u6298i\u016C\u2E2F\u2E34de\u803B\xF5\u40F5es\u0100;a\u01DB\u2E3As;\u6A36ml\u803B\xF6\u40F6bar;\u633D\u0AE1\u2E5E\0\u2E7D\0\u2E80\u2E9D\0\u2EA2\u2EB9\0\0\u2ECB\u0E9C\0\u2F13\0\0\u2F2B\u2FBC\0\u2FC8r\u0200;ast\u0403\u2E67\u2E72\u0E85\u8100\xB6;l\u2E6D\u2E6E\u40B6le\xEC\u0403\u0269\u2E78\0\0\u2E7Bm;\u6AF3;\u6AFDy;\u443Fr\u0280cimpt\u2E8B\u2E8F\u2E93\u1865\u2E97nt;\u4025od;\u402Eil;\u6030enk;\u6031r;\uC000\u{1D52D}\u0180imo\u2EA8\u2EB0\u2EB4\u0100;v\u2EAD\u2EAE\u43C6;\u43D5ma\xF4\u0A76ne;\u660E\u0180;tv\u2EBF\u2EC0\u2EC8\u43C0chfork\xBB\u1FFD;\u43D6\u0100au\u2ECF\u2EDFn\u0100ck\u2ED5\u2EDDk\u0100;h\u21F4\u2EDB;\u610E\xF6\u21F4s\u0480;abcdemst\u2EF3\u2EF4\u1908\u2EF9\u2EFD\u2F04\u2F06\u2F0A\u2F0E\u402Bcir;\u6A23ir;\u6A22\u0100ou\u1D40\u2F02;\u6A25;\u6A72n\u80BB\xB1\u0E9Dim;\u6A26wo;\u6A27\u0180ipu\u2F19\u2F20\u2F25ntint;\u6A15f;\uC000\u{1D561}nd\u803B\xA3\u40A3\u0500;Eaceinosu\u0EC8\u2F3F\u2F41\u2F44\u2F47\u2F81\u2F89\u2F92\u2F7E\u2FB6;\u6AB3p;\u6AB7u\xE5\u0ED9\u0100;c\u0ECE\u2F4C\u0300;acens\u0EC8\u2F59\u2F5F\u2F66\u2F68\u2F7Eppro\xF8\u2F43urlye\xF1\u0ED9\xF1\u0ECE\u0180aes\u2F6F\u2F76\u2F7Approx;\u6AB9qq;\u6AB5im;\u62E8i\xED\u0EDFme\u0100;s\u2F88\u0EAE\u6032\u0180Eas\u2F78\u2F90\u2F7A\xF0\u2F75\u0180dfp\u0EEC\u2F99\u2FAF\u0180als\u2FA0\u2FA5\u2FAAlar;\u632Eine;\u6312urf;\u6313\u0100;t\u0EFB\u2FB4\xEF\u0EFBrel;\u62B0\u0100ci\u2FC0\u2FC5r;\uC000\u{1D4C5};\u43C8ncsp;\u6008\u0300fiopsu\u2FDA\u22E2\u2FDF\u2FE5\u2FEB\u2FF1r;\uC000\u{1D52E}pf;\uC000\u{1D562}rime;\u6057cr;\uC000\u{1D4C6}\u0180aeo\u2FF8\u3009\u3013t\u0100ei\u2FFE\u3005rnion\xF3\u06B0nt;\u6A16st\u0100;e\u3010\u3011\u403F\xF1\u1F19\xF4\u0F14\u0A80ABHabcdefhilmnoprstux\u3040\u3051\u3055\u3059\u30E0\u310E\u312B\u3147\u3162\u3172\u318E\u3206\u3215\u3224\u3229\u3258\u326E\u3272\u3290\u32B0\u32B7\u0180art\u3047\u304A\u304Cr\xF2\u10B3\xF2\u03DDail;\u691Car\xF2\u1C65ar;\u6964\u0380cdenqrt\u3068\u3075\u3078\u307F\u308F\u3094\u30CC\u0100eu\u306D\u3071;\uC000\u223D\u0331te;\u4155i\xE3\u116Emptyv;\u69B3g\u0200;del\u0FD1\u3089\u308B\u308D;\u6992;\u69A5\xE5\u0FD1uo\u803B\xBB\u40BBr\u0580;abcfhlpstw\u0FDC\u30AC\u30AF\u30B7\u30B9\u30BC\u30BE\u30C0\u30C3\u30C7\u30CAp;\u6975\u0100;f\u0FE0\u30B4s;\u6920;\u6933s;\u691E\xEB\u225D\xF0\u272El;\u6945im;\u6974l;\u61A3;\u619D\u0100ai\u30D1\u30D5il;\u691Ao\u0100;n\u30DB\u30DC\u6236al\xF3\u0F1E\u0180abr\u30E7\u30EA\u30EEr\xF2\u17E5rk;\u6773\u0100ak\u30F3\u30FDc\u0100ek\u30F9\u30FB;\u407D;\u405D\u0100es\u3102\u3104;\u698Cl\u0100du\u310A\u310C;\u698E;\u6990\u0200aeuy\u3117\u311C\u3127\u3129ron;\u4159\u0100di\u3121\u3125il;\u4157\xEC\u0FF2\xE2\u30FA;\u4440\u0200clqs\u3134\u3137\u313D\u3144a;\u6937dhar;\u6969uo\u0100;r\u020E\u020Dh;\u61B3\u0180acg\u314E\u315F\u0F44l\u0200;ips\u0F78\u3158\u315B\u109Cn\xE5\u10BBar\xF4\u0FA9t;\u65AD\u0180ilr\u3169\u1023\u316Esht;\u697D;\uC000\u{1D52F}\u0100ao\u3177\u3186r\u0100du\u317D\u317F\xBB\u047B\u0100;l\u1091\u3184;\u696C\u0100;v\u318B\u318C\u43C1;\u43F1\u0180gns\u3195\u31F9\u31FCht\u0300ahlrst\u31A4\u31B0\u31C2\u31D8\u31E4\u31EErrow\u0100;t\u0FDC\u31ADa\xE9\u30C8arpoon\u0100du\u31BB\u31BFow\xEE\u317Ep\xBB\u1092eft\u0100ah\u31CA\u31D0rrow\xF3\u0FEAarpoon\xF3\u0551ightarrows;\u61C9quigarro\xF7\u30CBhreetimes;\u62CCg;\u42DAingdotse\xF1\u1F32\u0180ahm\u320D\u3210\u3213r\xF2\u0FEAa\xF2\u0551;\u600Foust\u0100;a\u321E\u321F\u63B1che\xBB\u321Fmid;\u6AEE\u0200abpt\u3232\u323D\u3240\u3252\u0100nr\u3237\u323Ag;\u67EDr;\u61FEr\xEB\u1003\u0180afl\u3247\u324A\u324Er;\u6986;\uC000\u{1D563}us;\u6A2Eimes;\u6A35\u0100ap\u325D\u3267r\u0100;g\u3263\u3264\u4029t;\u6994olint;\u6A12ar\xF2\u31E3\u0200achq\u327B\u3280\u10BC\u3285quo;\u603Ar;\uC000\u{1D4C7}\u0100bu\u30FB\u328Ao\u0100;r\u0214\u0213\u0180hir\u3297\u329B\u32A0re\xE5\u31F8mes;\u62CAi\u0200;efl\u32AA\u1059\u1821\u32AB\u65B9tri;\u69CEluhar;\u6968;\u611E\u0D61\u32D5\u32DB\u32DF\u332C\u3338\u3371\0\u337A\u33A4\0\0\u33EC\u33F0\0\u3428\u3448\u345A\u34AD\u34B1\u34CA\u34F1\0\u3616\0\0\u3633cute;\u415Bqu\xEF\u27BA\u0500;Eaceinpsy\u11ED\u32F3\u32F5\u32FF\u3302\u330B\u330F\u331F\u3326\u3329;\u6AB4\u01F0\u32FA\0\u32FC;\u6AB8on;\u4161u\xE5\u11FE\u0100;d\u11F3\u3307il;\u415Frc;\u415D\u0180Eas\u3316\u3318\u331B;\u6AB6p;\u6ABAim;\u62E9olint;\u6A13i\xED\u1204;\u4441ot\u0180;be\u3334\u1D47\u3335\u62C5;\u6A66\u0380Aacmstx\u3346\u334A\u3357\u335B\u335E\u3363\u336Drr;\u61D8r\u0100hr\u3350\u3352\xEB\u2228\u0100;o\u0A36\u0A34t\u803B\xA7\u40A7i;\u403Bwar;\u6929m\u0100in\u3369\xF0nu\xF3\xF1t;\u6736r\u0100;o\u3376\u2055\uC000\u{1D530}\u0200acoy\u3382\u3386\u3391\u33A0rp;\u666F\u0100hy\u338B\u338Fcy;\u4449;\u4448rt\u026D\u3399\0\0\u339Ci\xE4\u1464ara\xEC\u2E6F\u803B\xAD\u40AD\u0100gm\u33A8\u33B4ma\u0180;fv\u33B1\u33B2\u33B2\u43C3;\u43C2\u0400;deglnpr\u12AB\u33C5\u33C9\u33CE\u33D6\u33DE\u33E1\u33E6ot;\u6A6A\u0100;q\u12B1\u12B0\u0100;E\u33D3\u33D4\u6A9E;\u6AA0\u0100;E\u33DB\u33DC\u6A9D;\u6A9Fe;\u6246lus;\u6A24arr;\u6972ar\xF2\u113D\u0200aeit\u33F8\u3408\u340F\u3417\u0100ls\u33FD\u3404lsetm\xE9\u336Ahp;\u6A33parsl;\u69E4\u0100dl\u1463\u3414e;\u6323\u0100;e\u341C\u341D\u6AAA\u0100;s\u3422\u3423\u6AAC;\uC000\u2AAC\uFE00\u0180flp\u342E\u3433\u3442tcy;\u444C\u0100;b\u3438\u3439\u402F\u0100;a\u343E\u343F\u69C4r;\u633Ff;\uC000\u{1D564}a\u0100dr\u344D\u0402es\u0100;u\u3454\u3455\u6660it\xBB\u3455\u0180csu\u3460\u3479\u349F\u0100au\u3465\u346Fp\u0100;s\u1188\u346B;\uC000\u2293\uFE00p\u0100;s\u11B4\u3475;\uC000\u2294\uFE00u\u0100bp\u347F\u348F\u0180;es\u1197\u119C\u3486et\u0100;e\u1197\u348D\xF1\u119D\u0180;es\u11A8\u11AD\u3496et\u0100;e\u11A8\u349D\xF1\u11AE\u0180;af\u117B\u34A6\u05B0r\u0165\u34AB\u05B1\xBB\u117Car\xF2\u1148\u0200cemt\u34B9\u34BE\u34C2\u34C5r;\uC000\u{1D4C8}tm\xEE\xF1i\xEC\u3415ar\xE6\u11BE\u0100ar\u34CE\u34D5r\u0100;f\u34D4\u17BF\u6606\u0100an\u34DA\u34EDight\u0100ep\u34E3\u34EApsilo\xEE\u1EE0h\xE9\u2EAFs\xBB\u2852\u0280bcmnp\u34FB\u355E\u1209\u358B\u358E\u0480;Edemnprs\u350E\u350F\u3511\u3515\u351E\u3523\u352C\u3531\u3536\u6282;\u6AC5ot;\u6ABD\u0100;d\u11DA\u351Aot;\u6AC3ult;\u6AC1\u0100Ee\u3528\u352A;\u6ACB;\u628Alus;\u6ABFarr;\u6979\u0180eiu\u353D\u3552\u3555t\u0180;en\u350E\u3545\u354Bq\u0100;q\u11DA\u350Feq\u0100;q\u352B\u3528m;\u6AC7\u0100bp\u355A\u355C;\u6AD5;\u6AD3c\u0300;acens\u11ED\u356C\u3572\u3579\u357B\u3326ppro\xF8\u32FAurlye\xF1\u11FE\xF1\u11F3\u0180aes\u3582\u3588\u331Bppro\xF8\u331Aq\xF1\u3317g;\u666A\u0680123;Edehlmnps\u35A9\u35AC\u35AF\u121C\u35B2\u35B4\u35C0\u35C9\u35D5\u35DA\u35DF\u35E8\u35ED\u803B\xB9\u40B9\u803B\xB2\u40B2\u803B\xB3\u40B3;\u6AC6\u0100os\u35B9\u35BCt;\u6ABEub;\u6AD8\u0100;d\u1222\u35C5ot;\u6AC4s\u0100ou\u35CF\u35D2l;\u67C9b;\u6AD7arr;\u697Bult;\u6AC2\u0100Ee\u35E4\u35E6;\u6ACC;\u628Blus;\u6AC0\u0180eiu\u35F4\u3609\u360Ct\u0180;en\u121C\u35FC\u3602q\u0100;q\u1222\u35B2eq\u0100;q\u35E7\u35E4m;\u6AC8\u0100bp\u3611\u3613;\u6AD4;\u6AD6\u0180Aan\u361C\u3620\u362Drr;\u61D9r\u0100hr\u3626\u3628\xEB\u222E\u0100;o\u0A2B\u0A29war;\u692Alig\u803B\xDF\u40DF\u0BE1\u3651\u365D\u3660\u12CE\u3673\u3679\0\u367E\u36C2\0\0\0\0\0\u36DB\u3703\0\u3709\u376C\0\0\0\u3787\u0272\u3656\0\0\u365Bget;\u6316;\u43C4r\xEB\u0E5F\u0180aey\u3666\u366B\u3670ron;\u4165dil;\u4163;\u4442lrec;\u6315r;\uC000\u{1D531}\u0200eiko\u3686\u369D\u36B5\u36BC\u01F2\u368B\0\u3691e\u01004f\u1284\u1281a\u0180;sv\u3698\u3699\u369B\u43B8ym;\u43D1\u0100cn\u36A2\u36B2k\u0100as\u36A8\u36AEppro\xF8\u12C1im\xBB\u12ACs\xF0\u129E\u0100as\u36BA\u36AE\xF0\u12C1rn\u803B\xFE\u40FE\u01EC\u031F\u36C6\u22E7es\u8180\xD7;bd\u36CF\u36D0\u36D8\u40D7\u0100;a\u190F\u36D5r;\u6A31;\u6A30\u0180eps\u36E1\u36E3\u3700\xE1\u2A4D\u0200;bcf\u0486\u36EC\u36F0\u36F4ot;\u6336ir;\u6AF1\u0100;o\u36F9\u36FC\uC000\u{1D565}rk;\u6ADA\xE1\u3362rime;\u6034\u0180aip\u370F\u3712\u3764d\xE5\u1248\u0380adempst\u3721\u374D\u3740\u3751\u3757\u375C\u375Fngle\u0280;dlqr\u3730\u3731\u3736\u3740\u3742\u65B5own\xBB\u1DBBeft\u0100;e\u2800\u373E\xF1\u092E;\u625Cight\u0100;e\u32AA\u374B\xF1\u105Aot;\u65ECinus;\u6A3Alus;\u6A39b;\u69CDime;\u6A3Bezium;\u63E2\u0180cht\u3772\u377D\u3781\u0100ry\u3777\u377B;\uC000\u{1D4C9};\u4446cy;\u445Brok;\u4167\u0100io\u378B\u378Ex\xF4\u1777head\u0100lr\u3797\u37A0eftarro\xF7\u084Fightarrow\xBB\u0F5D\u0900AHabcdfghlmoprstuw\u37D0\u37D3\u37D7\u37E4\u37F0\u37FC\u380E\u381C\u3823\u3834\u3851\u385D\u386B\u38A9\u38CC\u38D2\u38EA\u38F6r\xF2\u03EDar;\u6963\u0100cr\u37DC\u37E2ute\u803B\xFA\u40FA\xF2\u1150r\u01E3\u37EA\0\u37EDy;\u445Eve;\u416D\u0100iy\u37F5\u37FArc\u803B\xFB\u40FB;\u4443\u0180abh\u3803\u3806\u380Br\xF2\u13ADlac;\u4171a\xF2\u13C3\u0100ir\u3813\u3818sht;\u697E;\uC000\u{1D532}rave\u803B\xF9\u40F9\u0161\u3827\u3831r\u0100lr\u382C\u382E\xBB\u0957\xBB\u1083lk;\u6580\u0100ct\u3839\u384D\u026F\u383F\0\0\u384Arn\u0100;e\u3845\u3846\u631Cr\xBB\u3846op;\u630Fri;\u65F8\u0100al\u3856\u385Acr;\u416B\u80BB\xA8\u0349\u0100gp\u3862\u3866on;\u4173f;\uC000\u{1D566}\u0300adhlsu\u114B\u3878\u387D\u1372\u3891\u38A0own\xE1\u13B3arpoon\u0100lr\u3888\u388Cef\xF4\u382Digh\xF4\u382Fi\u0180;hl\u3899\u389A\u389C\u43C5\xBB\u13FAon\xBB\u389Aparrows;\u61C8\u0180cit\u38B0\u38C4\u38C8\u026F\u38B6\0\0\u38C1rn\u0100;e\u38BC\u38BD\u631Dr\xBB\u38BDop;\u630Eng;\u416Fri;\u65F9cr;\uC000\u{1D4CA}\u0180dir\u38D9\u38DD\u38E2ot;\u62F0lde;\u4169i\u0100;f\u3730\u38E8\xBB\u1813\u0100am\u38EF\u38F2r\xF2\u38A8l\u803B\xFC\u40FCangle;\u69A7\u0780ABDacdeflnoprsz\u391C\u391F\u3929\u392D\u39B5\u39B8\u39BD\u39DF\u39E4\u39E8\u39F3\u39F9\u39FD\u3A01\u3A20r\xF2\u03F7ar\u0100;v\u3926\u3927\u6AE8;\u6AE9as\xE8\u03E1\u0100nr\u3932\u3937grt;\u699C\u0380eknprst\u34E3\u3946\u394B\u3952\u395D\u3964\u3996app\xE1\u2415othin\xE7\u1E96\u0180hir\u34EB\u2EC8\u3959op\xF4\u2FB5\u0100;h\u13B7\u3962\xEF\u318D\u0100iu\u3969\u396Dgm\xE1\u33B3\u0100bp\u3972\u3984setneq\u0100;q\u397D\u3980\uC000\u228A\uFE00;\uC000\u2ACB\uFE00setneq\u0100;q\u398F\u3992\uC000\u228B\uFE00;\uC000\u2ACC\uFE00\u0100hr\u399B\u399Fet\xE1\u369Ciangle\u0100lr\u39AA\u39AFeft\xBB\u0925ight\xBB\u1051y;\u4432ash\xBB\u1036\u0180elr\u39C4\u39D2\u39D7\u0180;be\u2DEA\u39CB\u39CFar;\u62BBq;\u625Alip;\u62EE\u0100bt\u39DC\u1468a\xF2\u1469r;\uC000\u{1D533}tr\xE9\u39AEsu\u0100bp\u39EF\u39F1\xBB\u0D1C\xBB\u0D59pf;\uC000\u{1D567}ro\xF0\u0EFBtr\xE9\u39B4\u0100cu\u3A06\u3A0Br;\uC000\u{1D4CB}\u0100bp\u3A10\u3A18n\u0100Ee\u3980\u3A16\xBB\u397En\u0100Ee\u3992\u3A1E\xBB\u3990igzag;\u699A\u0380cefoprs\u3A36\u3A3B\u3A56\u3A5B\u3A54\u3A61\u3A6Airc;\u4175\u0100di\u3A40\u3A51\u0100bg\u3A45\u3A49ar;\u6A5Fe\u0100;q\u15FA\u3A4F;\u6259erp;\u6118r;\uC000\u{1D534}pf;\uC000\u{1D568}\u0100;e\u1479\u3A66at\xE8\u1479cr;\uC000\u{1D4CC}\u0AE3\u178E\u3A87\0\u3A8B\0\u3A90\u3A9B\0\0\u3A9D\u3AA8\u3AAB\u3AAF\0\0\u3AC3\u3ACE\0\u3AD8\u17DC\u17DFtr\xE9\u17D1r;\uC000\u{1D535}\u0100Aa\u3A94\u3A97r\xF2\u03C3r\xF2\u09F6;\u43BE\u0100Aa\u3AA1\u3AA4r\xF2\u03B8r\xF2\u09EBa\xF0\u2713is;\u62FB\u0180dpt\u17A4\u3AB5\u3ABE\u0100fl\u3ABA\u17A9;\uC000\u{1D569}im\xE5\u17B2\u0100Aa\u3AC7\u3ACAr\xF2\u03CEr\xF2\u0A01\u0100cq\u3AD2\u17B8r;\uC000\u{1D4CD}\u0100pt\u17D6\u3ADCr\xE9\u17D4\u0400acefiosu\u3AF0\u3AFD\u3B08\u3B0C\u3B11\u3B15\u3B1B\u3B21c\u0100uy\u3AF6\u3AFBte\u803B\xFD\u40FD;\u444F\u0100iy\u3B02\u3B06rc;\u4177;\u444Bn\u803B\xA5\u40A5r;\uC000\u{1D536}cy;\u4457pf;\uC000\u{1D56A}cr;\uC000\u{1D4CE}\u0100cm\u3B26\u3B29y;\u444El\u803B\xFF\u40FF\u0500acdefhiosw\u3B42\u3B48\u3B54\u3B58\u3B64\u3B69\u3B6D\u3B74\u3B7A\u3B80cute;\u417A\u0100ay\u3B4D\u3B52ron;\u417E;\u4437ot;\u417C\u0100et\u3B5D\u3B61tr\xE6\u155Fa;\u43B6r;\uC000\u{1D537}cy;\u4436grarr;\u61DDpf;\uC000\u{1D56B}cr;\uC000\u{1D4CF}\u0100jn\u3B85\u3B87;\u600Dj;\u600C'.split("").map(function(c) {
          return c.charCodeAt(0);
        })
      );
    }
  });

  // node_modules/entities/lib/generated/decode-data-xml.js
  var require_decode_data_xml = __commonJS({
    "node_modules/entities/lib/generated/decode-data-xml.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = new Uint16Array(
        // prettier-ignore
        "\u0200aglq	\x1B\u026D\0\0p;\u4026os;\u4027t;\u403Et;\u403Cuot;\u4022".split("").map(function(c) {
          return c.charCodeAt(0);
        })
      );
    }
  });

  // node_modules/entities/lib/decode_codepoint.js
  var require_decode_codepoint = __commonJS({
    "node_modules/entities/lib/decode_codepoint.js"(exports) {
      "use strict";
      var _a;
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.replaceCodePoint = exports.fromCodePoint = void 0;
      var decodeMap = /* @__PURE__ */ new Map([
        [0, 65533],
        // C1 Unicode control character reference replacements
        [128, 8364],
        [130, 8218],
        [131, 402],
        [132, 8222],
        [133, 8230],
        [134, 8224],
        [135, 8225],
        [136, 710],
        [137, 8240],
        [138, 352],
        [139, 8249],
        [140, 338],
        [142, 381],
        [145, 8216],
        [146, 8217],
        [147, 8220],
        [148, 8221],
        [149, 8226],
        [150, 8211],
        [151, 8212],
        [152, 732],
        [153, 8482],
        [154, 353],
        [155, 8250],
        [156, 339],
        [158, 382],
        [159, 376]
      ]);
      exports.fromCodePoint = // eslint-disable-next-line @typescript-eslint/no-unnecessary-condition, node/no-unsupported-features/es-builtins
      (_a = String.fromCodePoint) !== null && _a !== void 0 ? _a : function(codePoint) {
        var output = "";
        if (codePoint > 65535) {
          codePoint -= 65536;
          output += String.fromCharCode(codePoint >>> 10 & 1023 | 55296);
          codePoint = 56320 | codePoint & 1023;
        }
        output += String.fromCharCode(codePoint);
        return output;
      };
      function replaceCodePoint(codePoint) {
        var _a2;
        if (codePoint >= 55296 && codePoint <= 57343 || codePoint > 1114111) {
          return 65533;
        }
        return (_a2 = decodeMap.get(codePoint)) !== null && _a2 !== void 0 ? _a2 : codePoint;
      }
      exports.replaceCodePoint = replaceCodePoint;
      function decodeCodePoint(codePoint) {
        return (0, exports.fromCodePoint)(replaceCodePoint(codePoint));
      }
      exports.default = decodeCodePoint;
    }
  });

  // node_modules/entities/lib/decode.js
  var require_decode = __commonJS({
    "node_modules/entities/lib/decode.js"(exports) {
      "use strict";
      var __createBinding = exports && exports.__createBinding || (Object.create ? (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        var desc = Object.getOwnPropertyDescriptor(m, k);
        if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
          desc = { enumerable: true, get: function() {
            return m[k];
          } };
        }
        Object.defineProperty(o, k2, desc);
      }) : (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        o[k2] = m[k];
      }));
      var __setModuleDefault = exports && exports.__setModuleDefault || (Object.create ? (function(o, v) {
        Object.defineProperty(o, "default", { enumerable: true, value: v });
      }) : function(o, v) {
        o["default"] = v;
      });
      var __importStar = exports && exports.__importStar || function(mod) {
        if (mod && mod.__esModule) return mod;
        var result = {};
        if (mod != null) {
          for (var k in mod) if (k !== "default" && Object.prototype.hasOwnProperty.call(mod, k)) __createBinding(result, mod, k);
        }
        __setModuleDefault(result, mod);
        return result;
      };
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.decodeXML = exports.decodeHTMLStrict = exports.decodeHTMLAttribute = exports.decodeHTML = exports.determineBranch = exports.EntityDecoder = exports.DecodingMode = exports.BinTrieFlags = exports.fromCodePoint = exports.replaceCodePoint = exports.decodeCodePoint = exports.xmlDecodeTree = exports.htmlDecodeTree = void 0;
      var decode_data_html_js_1 = __importDefault(require_decode_data_html());
      exports.htmlDecodeTree = decode_data_html_js_1.default;
      var decode_data_xml_js_1 = __importDefault(require_decode_data_xml());
      exports.xmlDecodeTree = decode_data_xml_js_1.default;
      var decode_codepoint_js_1 = __importStar(require_decode_codepoint());
      exports.decodeCodePoint = decode_codepoint_js_1.default;
      var decode_codepoint_js_2 = require_decode_codepoint();
      Object.defineProperty(exports, "replaceCodePoint", { enumerable: true, get: function() {
        return decode_codepoint_js_2.replaceCodePoint;
      } });
      Object.defineProperty(exports, "fromCodePoint", { enumerable: true, get: function() {
        return decode_codepoint_js_2.fromCodePoint;
      } });
      var CharCodes;
      (function(CharCodes2) {
        CharCodes2[CharCodes2["NUM"] = 35] = "NUM";
        CharCodes2[CharCodes2["SEMI"] = 59] = "SEMI";
        CharCodes2[CharCodes2["EQUALS"] = 61] = "EQUALS";
        CharCodes2[CharCodes2["ZERO"] = 48] = "ZERO";
        CharCodes2[CharCodes2["NINE"] = 57] = "NINE";
        CharCodes2[CharCodes2["LOWER_A"] = 97] = "LOWER_A";
        CharCodes2[CharCodes2["LOWER_F"] = 102] = "LOWER_F";
        CharCodes2[CharCodes2["LOWER_X"] = 120] = "LOWER_X";
        CharCodes2[CharCodes2["LOWER_Z"] = 122] = "LOWER_Z";
        CharCodes2[CharCodes2["UPPER_A"] = 65] = "UPPER_A";
        CharCodes2[CharCodes2["UPPER_F"] = 70] = "UPPER_F";
        CharCodes2[CharCodes2["UPPER_Z"] = 90] = "UPPER_Z";
      })(CharCodes || (CharCodes = {}));
      var TO_LOWER_BIT = 32;
      var BinTrieFlags;
      (function(BinTrieFlags2) {
        BinTrieFlags2[BinTrieFlags2["VALUE_LENGTH"] = 49152] = "VALUE_LENGTH";
        BinTrieFlags2[BinTrieFlags2["BRANCH_LENGTH"] = 16256] = "BRANCH_LENGTH";
        BinTrieFlags2[BinTrieFlags2["JUMP_TABLE"] = 127] = "JUMP_TABLE";
      })(BinTrieFlags = exports.BinTrieFlags || (exports.BinTrieFlags = {}));
      function isNumber(code) {
        return code >= CharCodes.ZERO && code <= CharCodes.NINE;
      }
      function isHexadecimalCharacter(code) {
        return code >= CharCodes.UPPER_A && code <= CharCodes.UPPER_F || code >= CharCodes.LOWER_A && code <= CharCodes.LOWER_F;
      }
      function isAsciiAlphaNumeric(code) {
        return code >= CharCodes.UPPER_A && code <= CharCodes.UPPER_Z || code >= CharCodes.LOWER_A && code <= CharCodes.LOWER_Z || isNumber(code);
      }
      function isEntityInAttributeInvalidEnd(code) {
        return code === CharCodes.EQUALS || isAsciiAlphaNumeric(code);
      }
      var EntityDecoderState;
      (function(EntityDecoderState2) {
        EntityDecoderState2[EntityDecoderState2["EntityStart"] = 0] = "EntityStart";
        EntityDecoderState2[EntityDecoderState2["NumericStart"] = 1] = "NumericStart";
        EntityDecoderState2[EntityDecoderState2["NumericDecimal"] = 2] = "NumericDecimal";
        EntityDecoderState2[EntityDecoderState2["NumericHex"] = 3] = "NumericHex";
        EntityDecoderState2[EntityDecoderState2["NamedEntity"] = 4] = "NamedEntity";
      })(EntityDecoderState || (EntityDecoderState = {}));
      var DecodingMode;
      (function(DecodingMode2) {
        DecodingMode2[DecodingMode2["Legacy"] = 0] = "Legacy";
        DecodingMode2[DecodingMode2["Strict"] = 1] = "Strict";
        DecodingMode2[DecodingMode2["Attribute"] = 2] = "Attribute";
      })(DecodingMode = exports.DecodingMode || (exports.DecodingMode = {}));
      var EntityDecoder = (
        /** @class */
        (function() {
          function EntityDecoder2(decodeTree, emitCodePoint, errors) {
            this.decodeTree = decodeTree;
            this.emitCodePoint = emitCodePoint;
            this.errors = errors;
            this.state = EntityDecoderState.EntityStart;
            this.consumed = 1;
            this.result = 0;
            this.treeIndex = 0;
            this.excess = 1;
            this.decodeMode = DecodingMode.Strict;
          }
          EntityDecoder2.prototype.startEntity = function(decodeMode) {
            this.decodeMode = decodeMode;
            this.state = EntityDecoderState.EntityStart;
            this.result = 0;
            this.treeIndex = 0;
            this.excess = 1;
            this.consumed = 1;
          };
          EntityDecoder2.prototype.write = function(str, offset) {
            switch (this.state) {
              case EntityDecoderState.EntityStart: {
                if (str.charCodeAt(offset) === CharCodes.NUM) {
                  this.state = EntityDecoderState.NumericStart;
                  this.consumed += 1;
                  return this.stateNumericStart(str, offset + 1);
                }
                this.state = EntityDecoderState.NamedEntity;
                return this.stateNamedEntity(str, offset);
              }
              case EntityDecoderState.NumericStart: {
                return this.stateNumericStart(str, offset);
              }
              case EntityDecoderState.NumericDecimal: {
                return this.stateNumericDecimal(str, offset);
              }
              case EntityDecoderState.NumericHex: {
                return this.stateNumericHex(str, offset);
              }
              case EntityDecoderState.NamedEntity: {
                return this.stateNamedEntity(str, offset);
              }
            }
          };
          EntityDecoder2.prototype.stateNumericStart = function(str, offset) {
            if (offset >= str.length) {
              return -1;
            }
            if ((str.charCodeAt(offset) | TO_LOWER_BIT) === CharCodes.LOWER_X) {
              this.state = EntityDecoderState.NumericHex;
              this.consumed += 1;
              return this.stateNumericHex(str, offset + 1);
            }
            this.state = EntityDecoderState.NumericDecimal;
            return this.stateNumericDecimal(str, offset);
          };
          EntityDecoder2.prototype.addToNumericResult = function(str, start, end, base) {
            if (start !== end) {
              var digitCount = end - start;
              this.result = this.result * Math.pow(base, digitCount) + parseInt(str.substr(start, digitCount), base);
              this.consumed += digitCount;
            }
          };
          EntityDecoder2.prototype.stateNumericHex = function(str, offset) {
            var startIdx = offset;
            while (offset < str.length) {
              var char = str.charCodeAt(offset);
              if (isNumber(char) || isHexadecimalCharacter(char)) {
                offset += 1;
              } else {
                this.addToNumericResult(str, startIdx, offset, 16);
                return this.emitNumericEntity(char, 3);
              }
            }
            this.addToNumericResult(str, startIdx, offset, 16);
            return -1;
          };
          EntityDecoder2.prototype.stateNumericDecimal = function(str, offset) {
            var startIdx = offset;
            while (offset < str.length) {
              var char = str.charCodeAt(offset);
              if (isNumber(char)) {
                offset += 1;
              } else {
                this.addToNumericResult(str, startIdx, offset, 10);
                return this.emitNumericEntity(char, 2);
              }
            }
            this.addToNumericResult(str, startIdx, offset, 10);
            return -1;
          };
          EntityDecoder2.prototype.emitNumericEntity = function(lastCp, expectedLength) {
            var _a;
            if (this.consumed <= expectedLength) {
              (_a = this.errors) === null || _a === void 0 ? void 0 : _a.absenceOfDigitsInNumericCharacterReference(this.consumed);
              return 0;
            }
            if (lastCp === CharCodes.SEMI) {
              this.consumed += 1;
            } else if (this.decodeMode === DecodingMode.Strict) {
              return 0;
            }
            this.emitCodePoint((0, decode_codepoint_js_1.replaceCodePoint)(this.result), this.consumed);
            if (this.errors) {
              if (lastCp !== CharCodes.SEMI) {
                this.errors.missingSemicolonAfterCharacterReference();
              }
              this.errors.validateNumericCharacterReference(this.result);
            }
            return this.consumed;
          };
          EntityDecoder2.prototype.stateNamedEntity = function(str, offset) {
            var decodeTree = this.decodeTree;
            var current = decodeTree[this.treeIndex];
            var valueLength = (current & BinTrieFlags.VALUE_LENGTH) >> 14;
            for (; offset < str.length; offset++, this.excess++) {
              var char = str.charCodeAt(offset);
              this.treeIndex = determineBranch(decodeTree, current, this.treeIndex + Math.max(1, valueLength), char);
              if (this.treeIndex < 0) {
                return this.result === 0 || // If we are parsing an attribute
                this.decodeMode === DecodingMode.Attribute && // We shouldn't have consumed any characters after the entity,
                (valueLength === 0 || // And there should be no invalid characters.
                isEntityInAttributeInvalidEnd(char)) ? 0 : this.emitNotTerminatedNamedEntity();
              }
              current = decodeTree[this.treeIndex];
              valueLength = (current & BinTrieFlags.VALUE_LENGTH) >> 14;
              if (valueLength !== 0) {
                if (char === CharCodes.SEMI) {
                  return this.emitNamedEntityData(this.treeIndex, valueLength, this.consumed + this.excess);
                }
                if (this.decodeMode !== DecodingMode.Strict) {
                  this.result = this.treeIndex;
                  this.consumed += this.excess;
                  this.excess = 0;
                }
              }
            }
            return -1;
          };
          EntityDecoder2.prototype.emitNotTerminatedNamedEntity = function() {
            var _a;
            var _b = this, result = _b.result, decodeTree = _b.decodeTree;
            var valueLength = (decodeTree[result] & BinTrieFlags.VALUE_LENGTH) >> 14;
            this.emitNamedEntityData(result, valueLength, this.consumed);
            (_a = this.errors) === null || _a === void 0 ? void 0 : _a.missingSemicolonAfterCharacterReference();
            return this.consumed;
          };
          EntityDecoder2.prototype.emitNamedEntityData = function(result, valueLength, consumed) {
            var decodeTree = this.decodeTree;
            this.emitCodePoint(valueLength === 1 ? decodeTree[result] & ~BinTrieFlags.VALUE_LENGTH : decodeTree[result + 1], consumed);
            if (valueLength === 3) {
              this.emitCodePoint(decodeTree[result + 2], consumed);
            }
            return consumed;
          };
          EntityDecoder2.prototype.end = function() {
            var _a;
            switch (this.state) {
              case EntityDecoderState.NamedEntity: {
                return this.result !== 0 && (this.decodeMode !== DecodingMode.Attribute || this.result === this.treeIndex) ? this.emitNotTerminatedNamedEntity() : 0;
              }
              // Otherwise, emit a numeric entity if we have one.
              case EntityDecoderState.NumericDecimal: {
                return this.emitNumericEntity(0, 2);
              }
              case EntityDecoderState.NumericHex: {
                return this.emitNumericEntity(0, 3);
              }
              case EntityDecoderState.NumericStart: {
                (_a = this.errors) === null || _a === void 0 ? void 0 : _a.absenceOfDigitsInNumericCharacterReference(this.consumed);
                return 0;
              }
              case EntityDecoderState.EntityStart: {
                return 0;
              }
            }
          };
          return EntityDecoder2;
        })()
      );
      exports.EntityDecoder = EntityDecoder;
      function getDecoder(decodeTree) {
        var ret = "";
        var decoder = new EntityDecoder(decodeTree, function(str) {
          return ret += (0, decode_codepoint_js_1.fromCodePoint)(str);
        });
        return function decodeWithTrie(str, decodeMode) {
          var lastIndex = 0;
          var offset = 0;
          while ((offset = str.indexOf("&", offset)) >= 0) {
            ret += str.slice(lastIndex, offset);
            decoder.startEntity(decodeMode);
            var len = decoder.write(
              str,
              // Skip the "&"
              offset + 1
            );
            if (len < 0) {
              lastIndex = offset + decoder.end();
              break;
            }
            lastIndex = offset + len;
            offset = len === 0 ? lastIndex + 1 : lastIndex;
          }
          var result = ret + str.slice(lastIndex);
          ret = "";
          return result;
        };
      }
      function determineBranch(decodeTree, current, nodeIdx, char) {
        var branchCount = (current & BinTrieFlags.BRANCH_LENGTH) >> 7;
        var jumpOffset = current & BinTrieFlags.JUMP_TABLE;
        if (branchCount === 0) {
          return jumpOffset !== 0 && char === jumpOffset ? nodeIdx : -1;
        }
        if (jumpOffset) {
          var value = char - jumpOffset;
          return value < 0 || value >= branchCount ? -1 : decodeTree[nodeIdx + value] - 1;
        }
        var lo = nodeIdx;
        var hi = lo + branchCount - 1;
        while (lo <= hi) {
          var mid = lo + hi >>> 1;
          var midVal = decodeTree[mid];
          if (midVal < char) {
            lo = mid + 1;
          } else if (midVal > char) {
            hi = mid - 1;
          } else {
            return decodeTree[mid + branchCount];
          }
        }
        return -1;
      }
      exports.determineBranch = determineBranch;
      var htmlDecoder = getDecoder(decode_data_html_js_1.default);
      var xmlDecoder = getDecoder(decode_data_xml_js_1.default);
      function decodeHTML(str, mode) {
        if (mode === void 0) {
          mode = DecodingMode.Legacy;
        }
        return htmlDecoder(str, mode);
      }
      exports.decodeHTML = decodeHTML;
      function decodeHTMLAttribute(str) {
        return htmlDecoder(str, DecodingMode.Attribute);
      }
      exports.decodeHTMLAttribute = decodeHTMLAttribute;
      function decodeHTMLStrict(str) {
        return htmlDecoder(str, DecodingMode.Strict);
      }
      exports.decodeHTMLStrict = decodeHTMLStrict;
      function decodeXML(str) {
        return xmlDecoder(str, DecodingMode.Strict);
      }
      exports.decodeXML = decodeXML;
    }
  });

  // node_modules/entities/lib/generated/encode-html.js
  var require_encode_html = __commonJS({
    "node_modules/entities/lib/generated/encode-html.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      function restoreDiff(arr) {
        for (var i = 1; i < arr.length; i++) {
          arr[i][0] += arr[i - 1][0] + 1;
        }
        return arr;
      }
      exports.default = new Map(/* @__PURE__ */ restoreDiff([[9, "&Tab;"], [0, "&NewLine;"], [22, "&excl;"], [0, "&quot;"], [0, "&num;"], [0, "&dollar;"], [0, "&percnt;"], [0, "&amp;"], [0, "&apos;"], [0, "&lpar;"], [0, "&rpar;"], [0, "&ast;"], [0, "&plus;"], [0, "&comma;"], [1, "&period;"], [0, "&sol;"], [10, "&colon;"], [0, "&semi;"], [0, { v: "&lt;", n: 8402, o: "&nvlt;" }], [0, { v: "&equals;", n: 8421, o: "&bne;" }], [0, { v: "&gt;", n: 8402, o: "&nvgt;" }], [0, "&quest;"], [0, "&commat;"], [26, "&lbrack;"], [0, "&bsol;"], [0, "&rbrack;"], [0, "&Hat;"], [0, "&lowbar;"], [0, "&DiacriticalGrave;"], [5, { n: 106, o: "&fjlig;" }], [20, "&lbrace;"], [0, "&verbar;"], [0, "&rbrace;"], [34, "&nbsp;"], [0, "&iexcl;"], [0, "&cent;"], [0, "&pound;"], [0, "&curren;"], [0, "&yen;"], [0, "&brvbar;"], [0, "&sect;"], [0, "&die;"], [0, "&copy;"], [0, "&ordf;"], [0, "&laquo;"], [0, "&not;"], [0, "&shy;"], [0, "&circledR;"], [0, "&macr;"], [0, "&deg;"], [0, "&PlusMinus;"], [0, "&sup2;"], [0, "&sup3;"], [0, "&acute;"], [0, "&micro;"], [0, "&para;"], [0, "&centerdot;"], [0, "&cedil;"], [0, "&sup1;"], [0, "&ordm;"], [0, "&raquo;"], [0, "&frac14;"], [0, "&frac12;"], [0, "&frac34;"], [0, "&iquest;"], [0, "&Agrave;"], [0, "&Aacute;"], [0, "&Acirc;"], [0, "&Atilde;"], [0, "&Auml;"], [0, "&angst;"], [0, "&AElig;"], [0, "&Ccedil;"], [0, "&Egrave;"], [0, "&Eacute;"], [0, "&Ecirc;"], [0, "&Euml;"], [0, "&Igrave;"], [0, "&Iacute;"], [0, "&Icirc;"], [0, "&Iuml;"], [0, "&ETH;"], [0, "&Ntilde;"], [0, "&Ograve;"], [0, "&Oacute;"], [0, "&Ocirc;"], [0, "&Otilde;"], [0, "&Ouml;"], [0, "&times;"], [0, "&Oslash;"], [0, "&Ugrave;"], [0, "&Uacute;"], [0, "&Ucirc;"], [0, "&Uuml;"], [0, "&Yacute;"], [0, "&THORN;"], [0, "&szlig;"], [0, "&agrave;"], [0, "&aacute;"], [0, "&acirc;"], [0, "&atilde;"], [0, "&auml;"], [0, "&aring;"], [0, "&aelig;"], [0, "&ccedil;"], [0, "&egrave;"], [0, "&eacute;"], [0, "&ecirc;"], [0, "&euml;"], [0, "&igrave;"], [0, "&iacute;"], [0, "&icirc;"], [0, "&iuml;"], [0, "&eth;"], [0, "&ntilde;"], [0, "&ograve;"], [0, "&oacute;"], [0, "&ocirc;"], [0, "&otilde;"], [0, "&ouml;"], [0, "&div;"], [0, "&oslash;"], [0, "&ugrave;"], [0, "&uacute;"], [0, "&ucirc;"], [0, "&uuml;"], [0, "&yacute;"], [0, "&thorn;"], [0, "&yuml;"], [0, "&Amacr;"], [0, "&amacr;"], [0, "&Abreve;"], [0, "&abreve;"], [0, "&Aogon;"], [0, "&aogon;"], [0, "&Cacute;"], [0, "&cacute;"], [0, "&Ccirc;"], [0, "&ccirc;"], [0, "&Cdot;"], [0, "&cdot;"], [0, "&Ccaron;"], [0, "&ccaron;"], [0, "&Dcaron;"], [0, "&dcaron;"], [0, "&Dstrok;"], [0, "&dstrok;"], [0, "&Emacr;"], [0, "&emacr;"], [2, "&Edot;"], [0, "&edot;"], [0, "&Eogon;"], [0, "&eogon;"], [0, "&Ecaron;"], [0, "&ecaron;"], [0, "&Gcirc;"], [0, "&gcirc;"], [0, "&Gbreve;"], [0, "&gbreve;"], [0, "&Gdot;"], [0, "&gdot;"], [0, "&Gcedil;"], [1, "&Hcirc;"], [0, "&hcirc;"], [0, "&Hstrok;"], [0, "&hstrok;"], [0, "&Itilde;"], [0, "&itilde;"], [0, "&Imacr;"], [0, "&imacr;"], [2, "&Iogon;"], [0, "&iogon;"], [0, "&Idot;"], [0, "&imath;"], [0, "&IJlig;"], [0, "&ijlig;"], [0, "&Jcirc;"], [0, "&jcirc;"], [0, "&Kcedil;"], [0, "&kcedil;"], [0, "&kgreen;"], [0, "&Lacute;"], [0, "&lacute;"], [0, "&Lcedil;"], [0, "&lcedil;"], [0, "&Lcaron;"], [0, "&lcaron;"], [0, "&Lmidot;"], [0, "&lmidot;"], [0, "&Lstrok;"], [0, "&lstrok;"], [0, "&Nacute;"], [0, "&nacute;"], [0, "&Ncedil;"], [0, "&ncedil;"], [0, "&Ncaron;"], [0, "&ncaron;"], [0, "&napos;"], [0, "&ENG;"], [0, "&eng;"], [0, "&Omacr;"], [0, "&omacr;"], [2, "&Odblac;"], [0, "&odblac;"], [0, "&OElig;"], [0, "&oelig;"], [0, "&Racute;"], [0, "&racute;"], [0, "&Rcedil;"], [0, "&rcedil;"], [0, "&Rcaron;"], [0, "&rcaron;"], [0, "&Sacute;"], [0, "&sacute;"], [0, "&Scirc;"], [0, "&scirc;"], [0, "&Scedil;"], [0, "&scedil;"], [0, "&Scaron;"], [0, "&scaron;"], [0, "&Tcedil;"], [0, "&tcedil;"], [0, "&Tcaron;"], [0, "&tcaron;"], [0, "&Tstrok;"], [0, "&tstrok;"], [0, "&Utilde;"], [0, "&utilde;"], [0, "&Umacr;"], [0, "&umacr;"], [0, "&Ubreve;"], [0, "&ubreve;"], [0, "&Uring;"], [0, "&uring;"], [0, "&Udblac;"], [0, "&udblac;"], [0, "&Uogon;"], [0, "&uogon;"], [0, "&Wcirc;"], [0, "&wcirc;"], [0, "&Ycirc;"], [0, "&ycirc;"], [0, "&Yuml;"], [0, "&Zacute;"], [0, "&zacute;"], [0, "&Zdot;"], [0, "&zdot;"], [0, "&Zcaron;"], [0, "&zcaron;"], [19, "&fnof;"], [34, "&imped;"], [63, "&gacute;"], [65, "&jmath;"], [142, "&circ;"], [0, "&caron;"], [16, "&breve;"], [0, "&DiacriticalDot;"], [0, "&ring;"], [0, "&ogon;"], [0, "&DiacriticalTilde;"], [0, "&dblac;"], [51, "&DownBreve;"], [127, "&Alpha;"], [0, "&Beta;"], [0, "&Gamma;"], [0, "&Delta;"], [0, "&Epsilon;"], [0, "&Zeta;"], [0, "&Eta;"], [0, "&Theta;"], [0, "&Iota;"], [0, "&Kappa;"], [0, "&Lambda;"], [0, "&Mu;"], [0, "&Nu;"], [0, "&Xi;"], [0, "&Omicron;"], [0, "&Pi;"], [0, "&Rho;"], [1, "&Sigma;"], [0, "&Tau;"], [0, "&Upsilon;"], [0, "&Phi;"], [0, "&Chi;"], [0, "&Psi;"], [0, "&ohm;"], [7, "&alpha;"], [0, "&beta;"], [0, "&gamma;"], [0, "&delta;"], [0, "&epsi;"], [0, "&zeta;"], [0, "&eta;"], [0, "&theta;"], [0, "&iota;"], [0, "&kappa;"], [0, "&lambda;"], [0, "&mu;"], [0, "&nu;"], [0, "&xi;"], [0, "&omicron;"], [0, "&pi;"], [0, "&rho;"], [0, "&sigmaf;"], [0, "&sigma;"], [0, "&tau;"], [0, "&upsi;"], [0, "&phi;"], [0, "&chi;"], [0, "&psi;"], [0, "&omega;"], [7, "&thetasym;"], [0, "&Upsi;"], [2, "&phiv;"], [0, "&piv;"], [5, "&Gammad;"], [0, "&digamma;"], [18, "&kappav;"], [0, "&rhov;"], [3, "&epsiv;"], [0, "&backepsilon;"], [10, "&IOcy;"], [0, "&DJcy;"], [0, "&GJcy;"], [0, "&Jukcy;"], [0, "&DScy;"], [0, "&Iukcy;"], [0, "&YIcy;"], [0, "&Jsercy;"], [0, "&LJcy;"], [0, "&NJcy;"], [0, "&TSHcy;"], [0, "&KJcy;"], [1, "&Ubrcy;"], [0, "&DZcy;"], [0, "&Acy;"], [0, "&Bcy;"], [0, "&Vcy;"], [0, "&Gcy;"], [0, "&Dcy;"], [0, "&IEcy;"], [0, "&ZHcy;"], [0, "&Zcy;"], [0, "&Icy;"], [0, "&Jcy;"], [0, "&Kcy;"], [0, "&Lcy;"], [0, "&Mcy;"], [0, "&Ncy;"], [0, "&Ocy;"], [0, "&Pcy;"], [0, "&Rcy;"], [0, "&Scy;"], [0, "&Tcy;"], [0, "&Ucy;"], [0, "&Fcy;"], [0, "&KHcy;"], [0, "&TScy;"], [0, "&CHcy;"], [0, "&SHcy;"], [0, "&SHCHcy;"], [0, "&HARDcy;"], [0, "&Ycy;"], [0, "&SOFTcy;"], [0, "&Ecy;"], [0, "&YUcy;"], [0, "&YAcy;"], [0, "&acy;"], [0, "&bcy;"], [0, "&vcy;"], [0, "&gcy;"], [0, "&dcy;"], [0, "&iecy;"], [0, "&zhcy;"], [0, "&zcy;"], [0, "&icy;"], [0, "&jcy;"], [0, "&kcy;"], [0, "&lcy;"], [0, "&mcy;"], [0, "&ncy;"], [0, "&ocy;"], [0, "&pcy;"], [0, "&rcy;"], [0, "&scy;"], [0, "&tcy;"], [0, "&ucy;"], [0, "&fcy;"], [0, "&khcy;"], [0, "&tscy;"], [0, "&chcy;"], [0, "&shcy;"], [0, "&shchcy;"], [0, "&hardcy;"], [0, "&ycy;"], [0, "&softcy;"], [0, "&ecy;"], [0, "&yucy;"], [0, "&yacy;"], [1, "&iocy;"], [0, "&djcy;"], [0, "&gjcy;"], [0, "&jukcy;"], [0, "&dscy;"], [0, "&iukcy;"], [0, "&yicy;"], [0, "&jsercy;"], [0, "&ljcy;"], [0, "&njcy;"], [0, "&tshcy;"], [0, "&kjcy;"], [1, "&ubrcy;"], [0, "&dzcy;"], [7074, "&ensp;"], [0, "&emsp;"], [0, "&emsp13;"], [0, "&emsp14;"], [1, "&numsp;"], [0, "&puncsp;"], [0, "&ThinSpace;"], [0, "&hairsp;"], [0, "&NegativeMediumSpace;"], [0, "&zwnj;"], [0, "&zwj;"], [0, "&lrm;"], [0, "&rlm;"], [0, "&dash;"], [2, "&ndash;"], [0, "&mdash;"], [0, "&horbar;"], [0, "&Verbar;"], [1, "&lsquo;"], [0, "&CloseCurlyQuote;"], [0, "&lsquor;"], [1, "&ldquo;"], [0, "&CloseCurlyDoubleQuote;"], [0, "&bdquo;"], [1, "&dagger;"], [0, "&Dagger;"], [0, "&bull;"], [2, "&nldr;"], [0, "&hellip;"], [9, "&permil;"], [0, "&pertenk;"], [0, "&prime;"], [0, "&Prime;"], [0, "&tprime;"], [0, "&backprime;"], [3, "&lsaquo;"], [0, "&rsaquo;"], [3, "&oline;"], [2, "&caret;"], [1, "&hybull;"], [0, "&frasl;"], [10, "&bsemi;"], [7, "&qprime;"], [7, { v: "&MediumSpace;", n: 8202, o: "&ThickSpace;" }], [0, "&NoBreak;"], [0, "&af;"], [0, "&InvisibleTimes;"], [0, "&ic;"], [72, "&euro;"], [46, "&tdot;"], [0, "&DotDot;"], [37, "&complexes;"], [2, "&incare;"], [4, "&gscr;"], [0, "&hamilt;"], [0, "&Hfr;"], [0, "&Hopf;"], [0, "&planckh;"], [0, "&hbar;"], [0, "&imagline;"], [0, "&Ifr;"], [0, "&lagran;"], [0, "&ell;"], [1, "&naturals;"], [0, "&numero;"], [0, "&copysr;"], [0, "&weierp;"], [0, "&Popf;"], [0, "&Qopf;"], [0, "&realine;"], [0, "&real;"], [0, "&reals;"], [0, "&rx;"], [3, "&trade;"], [1, "&integers;"], [2, "&mho;"], [0, "&zeetrf;"], [0, "&iiota;"], [2, "&bernou;"], [0, "&Cayleys;"], [1, "&escr;"], [0, "&Escr;"], [0, "&Fouriertrf;"], [1, "&Mellintrf;"], [0, "&order;"], [0, "&alefsym;"], [0, "&beth;"], [0, "&gimel;"], [0, "&daleth;"], [12, "&CapitalDifferentialD;"], [0, "&dd;"], [0, "&ee;"], [0, "&ii;"], [10, "&frac13;"], [0, "&frac23;"], [0, "&frac15;"], [0, "&frac25;"], [0, "&frac35;"], [0, "&frac45;"], [0, "&frac16;"], [0, "&frac56;"], [0, "&frac18;"], [0, "&frac38;"], [0, "&frac58;"], [0, "&frac78;"], [49, "&larr;"], [0, "&ShortUpArrow;"], [0, "&rarr;"], [0, "&darr;"], [0, "&harr;"], [0, "&updownarrow;"], [0, "&nwarr;"], [0, "&nearr;"], [0, "&LowerRightArrow;"], [0, "&LowerLeftArrow;"], [0, "&nlarr;"], [0, "&nrarr;"], [1, { v: "&rarrw;", n: 824, o: "&nrarrw;" }], [0, "&Larr;"], [0, "&Uarr;"], [0, "&Rarr;"], [0, "&Darr;"], [0, "&larrtl;"], [0, "&rarrtl;"], [0, "&LeftTeeArrow;"], [0, "&mapstoup;"], [0, "&map;"], [0, "&DownTeeArrow;"], [1, "&hookleftarrow;"], [0, "&hookrightarrow;"], [0, "&larrlp;"], [0, "&looparrowright;"], [0, "&harrw;"], [0, "&nharr;"], [1, "&lsh;"], [0, "&rsh;"], [0, "&ldsh;"], [0, "&rdsh;"], [1, "&crarr;"], [0, "&cularr;"], [0, "&curarr;"], [2, "&circlearrowleft;"], [0, "&circlearrowright;"], [0, "&leftharpoonup;"], [0, "&DownLeftVector;"], [0, "&RightUpVector;"], [0, "&LeftUpVector;"], [0, "&rharu;"], [0, "&DownRightVector;"], [0, "&dharr;"], [0, "&dharl;"], [0, "&RightArrowLeftArrow;"], [0, "&udarr;"], [0, "&LeftArrowRightArrow;"], [0, "&leftleftarrows;"], [0, "&upuparrows;"], [0, "&rightrightarrows;"], [0, "&ddarr;"], [0, "&leftrightharpoons;"], [0, "&Equilibrium;"], [0, "&nlArr;"], [0, "&nhArr;"], [0, "&nrArr;"], [0, "&DoubleLeftArrow;"], [0, "&DoubleUpArrow;"], [0, "&DoubleRightArrow;"], [0, "&dArr;"], [0, "&DoubleLeftRightArrow;"], [0, "&DoubleUpDownArrow;"], [0, "&nwArr;"], [0, "&neArr;"], [0, "&seArr;"], [0, "&swArr;"], [0, "&lAarr;"], [0, "&rAarr;"], [1, "&zigrarr;"], [6, "&larrb;"], [0, "&rarrb;"], [15, "&DownArrowUpArrow;"], [7, "&loarr;"], [0, "&roarr;"], [0, "&hoarr;"], [0, "&forall;"], [0, "&comp;"], [0, { v: "&part;", n: 824, o: "&npart;" }], [0, "&exist;"], [0, "&nexist;"], [0, "&empty;"], [1, "&Del;"], [0, "&Element;"], [0, "&NotElement;"], [1, "&ni;"], [0, "&notni;"], [2, "&prod;"], [0, "&coprod;"], [0, "&sum;"], [0, "&minus;"], [0, "&MinusPlus;"], [0, "&dotplus;"], [1, "&Backslash;"], [0, "&lowast;"], [0, "&compfn;"], [1, "&radic;"], [2, "&prop;"], [0, "&infin;"], [0, "&angrt;"], [0, { v: "&ang;", n: 8402, o: "&nang;" }], [0, "&angmsd;"], [0, "&angsph;"], [0, "&mid;"], [0, "&nmid;"], [0, "&DoubleVerticalBar;"], [0, "&NotDoubleVerticalBar;"], [0, "&and;"], [0, "&or;"], [0, { v: "&cap;", n: 65024, o: "&caps;" }], [0, { v: "&cup;", n: 65024, o: "&cups;" }], [0, "&int;"], [0, "&Int;"], [0, "&iiint;"], [0, "&conint;"], [0, "&Conint;"], [0, "&Cconint;"], [0, "&cwint;"], [0, "&ClockwiseContourIntegral;"], [0, "&awconint;"], [0, "&there4;"], [0, "&becaus;"], [0, "&ratio;"], [0, "&Colon;"], [0, "&dotminus;"], [1, "&mDDot;"], [0, "&homtht;"], [0, { v: "&sim;", n: 8402, o: "&nvsim;" }], [0, { v: "&backsim;", n: 817, o: "&race;" }], [0, { v: "&ac;", n: 819, o: "&acE;" }], [0, "&acd;"], [0, "&VerticalTilde;"], [0, "&NotTilde;"], [0, { v: "&eqsim;", n: 824, o: "&nesim;" }], [0, "&sime;"], [0, "&NotTildeEqual;"], [0, "&cong;"], [0, "&simne;"], [0, "&ncong;"], [0, "&ap;"], [0, "&nap;"], [0, "&ape;"], [0, { v: "&apid;", n: 824, o: "&napid;" }], [0, "&backcong;"], [0, { v: "&asympeq;", n: 8402, o: "&nvap;" }], [0, { v: "&bump;", n: 824, o: "&nbump;" }], [0, { v: "&bumpe;", n: 824, o: "&nbumpe;" }], [0, { v: "&doteq;", n: 824, o: "&nedot;" }], [0, "&doteqdot;"], [0, "&efDot;"], [0, "&erDot;"], [0, "&Assign;"], [0, "&ecolon;"], [0, "&ecir;"], [0, "&circeq;"], [1, "&wedgeq;"], [0, "&veeeq;"], [1, "&triangleq;"], [2, "&equest;"], [0, "&ne;"], [0, { v: "&Congruent;", n: 8421, o: "&bnequiv;" }], [0, "&nequiv;"], [1, { v: "&le;", n: 8402, o: "&nvle;" }], [0, { v: "&ge;", n: 8402, o: "&nvge;" }], [0, { v: "&lE;", n: 824, o: "&nlE;" }], [0, { v: "&gE;", n: 824, o: "&ngE;" }], [0, { v: "&lnE;", n: 65024, o: "&lvertneqq;" }], [0, { v: "&gnE;", n: 65024, o: "&gvertneqq;" }], [0, { v: "&ll;", n: new Map(/* @__PURE__ */ restoreDiff([[824, "&nLtv;"], [7577, "&nLt;"]])) }], [0, { v: "&gg;", n: new Map(/* @__PURE__ */ restoreDiff([[824, "&nGtv;"], [7577, "&nGt;"]])) }], [0, "&between;"], [0, "&NotCupCap;"], [0, "&nless;"], [0, "&ngt;"], [0, "&nle;"], [0, "&nge;"], [0, "&lesssim;"], [0, "&GreaterTilde;"], [0, "&nlsim;"], [0, "&ngsim;"], [0, "&LessGreater;"], [0, "&gl;"], [0, "&NotLessGreater;"], [0, "&NotGreaterLess;"], [0, "&pr;"], [0, "&sc;"], [0, "&prcue;"], [0, "&sccue;"], [0, "&PrecedesTilde;"], [0, { v: "&scsim;", n: 824, o: "&NotSucceedsTilde;" }], [0, "&NotPrecedes;"], [0, "&NotSucceeds;"], [0, { v: "&sub;", n: 8402, o: "&NotSubset;" }], [0, { v: "&sup;", n: 8402, o: "&NotSuperset;" }], [0, "&nsub;"], [0, "&nsup;"], [0, "&sube;"], [0, "&supe;"], [0, "&NotSubsetEqual;"], [0, "&NotSupersetEqual;"], [0, { v: "&subne;", n: 65024, o: "&varsubsetneq;" }], [0, { v: "&supne;", n: 65024, o: "&varsupsetneq;" }], [1, "&cupdot;"], [0, "&UnionPlus;"], [0, { v: "&sqsub;", n: 824, o: "&NotSquareSubset;" }], [0, { v: "&sqsup;", n: 824, o: "&NotSquareSuperset;" }], [0, "&sqsube;"], [0, "&sqsupe;"], [0, { v: "&sqcap;", n: 65024, o: "&sqcaps;" }], [0, { v: "&sqcup;", n: 65024, o: "&sqcups;" }], [0, "&CirclePlus;"], [0, "&CircleMinus;"], [0, "&CircleTimes;"], [0, "&osol;"], [0, "&CircleDot;"], [0, "&circledcirc;"], [0, "&circledast;"], [1, "&circleddash;"], [0, "&boxplus;"], [0, "&boxminus;"], [0, "&boxtimes;"], [0, "&dotsquare;"], [0, "&RightTee;"], [0, "&dashv;"], [0, "&DownTee;"], [0, "&bot;"], [1, "&models;"], [0, "&DoubleRightTee;"], [0, "&Vdash;"], [0, "&Vvdash;"], [0, "&VDash;"], [0, "&nvdash;"], [0, "&nvDash;"], [0, "&nVdash;"], [0, "&nVDash;"], [0, "&prurel;"], [1, "&LeftTriangle;"], [0, "&RightTriangle;"], [0, { v: "&LeftTriangleEqual;", n: 8402, o: "&nvltrie;" }], [0, { v: "&RightTriangleEqual;", n: 8402, o: "&nvrtrie;" }], [0, "&origof;"], [0, "&imof;"], [0, "&multimap;"], [0, "&hercon;"], [0, "&intcal;"], [0, "&veebar;"], [1, "&barvee;"], [0, "&angrtvb;"], [0, "&lrtri;"], [0, "&bigwedge;"], [0, "&bigvee;"], [0, "&bigcap;"], [0, "&bigcup;"], [0, "&diam;"], [0, "&sdot;"], [0, "&sstarf;"], [0, "&divideontimes;"], [0, "&bowtie;"], [0, "&ltimes;"], [0, "&rtimes;"], [0, "&leftthreetimes;"], [0, "&rightthreetimes;"], [0, "&backsimeq;"], [0, "&curlyvee;"], [0, "&curlywedge;"], [0, "&Sub;"], [0, "&Sup;"], [0, "&Cap;"], [0, "&Cup;"], [0, "&fork;"], [0, "&epar;"], [0, "&lessdot;"], [0, "&gtdot;"], [0, { v: "&Ll;", n: 824, o: "&nLl;" }], [0, { v: "&Gg;", n: 824, o: "&nGg;" }], [0, { v: "&leg;", n: 65024, o: "&lesg;" }], [0, { v: "&gel;", n: 65024, o: "&gesl;" }], [2, "&cuepr;"], [0, "&cuesc;"], [0, "&NotPrecedesSlantEqual;"], [0, "&NotSucceedsSlantEqual;"], [0, "&NotSquareSubsetEqual;"], [0, "&NotSquareSupersetEqual;"], [2, "&lnsim;"], [0, "&gnsim;"], [0, "&precnsim;"], [0, "&scnsim;"], [0, "&nltri;"], [0, "&NotRightTriangle;"], [0, "&nltrie;"], [0, "&NotRightTriangleEqual;"], [0, "&vellip;"], [0, "&ctdot;"], [0, "&utdot;"], [0, "&dtdot;"], [0, "&disin;"], [0, "&isinsv;"], [0, "&isins;"], [0, { v: "&isindot;", n: 824, o: "&notindot;" }], [0, "&notinvc;"], [0, "&notinvb;"], [1, { v: "&isinE;", n: 824, o: "&notinE;" }], [0, "&nisd;"], [0, "&xnis;"], [0, "&nis;"], [0, "&notnivc;"], [0, "&notnivb;"], [6, "&barwed;"], [0, "&Barwed;"], [1, "&lceil;"], [0, "&rceil;"], [0, "&LeftFloor;"], [0, "&rfloor;"], [0, "&drcrop;"], [0, "&dlcrop;"], [0, "&urcrop;"], [0, "&ulcrop;"], [0, "&bnot;"], [1, "&profline;"], [0, "&profsurf;"], [1, "&telrec;"], [0, "&target;"], [5, "&ulcorn;"], [0, "&urcorn;"], [0, "&dlcorn;"], [0, "&drcorn;"], [2, "&frown;"], [0, "&smile;"], [9, "&cylcty;"], [0, "&profalar;"], [7, "&topbot;"], [6, "&ovbar;"], [1, "&solbar;"], [60, "&angzarr;"], [51, "&lmoustache;"], [0, "&rmoustache;"], [2, "&OverBracket;"], [0, "&bbrk;"], [0, "&bbrktbrk;"], [37, "&OverParenthesis;"], [0, "&UnderParenthesis;"], [0, "&OverBrace;"], [0, "&UnderBrace;"], [2, "&trpezium;"], [4, "&elinters;"], [59, "&blank;"], [164, "&circledS;"], [55, "&boxh;"], [1, "&boxv;"], [9, "&boxdr;"], [3, "&boxdl;"], [3, "&boxur;"], [3, "&boxul;"], [3, "&boxvr;"], [7, "&boxvl;"], [7, "&boxhd;"], [7, "&boxhu;"], [7, "&boxvh;"], [19, "&boxH;"], [0, "&boxV;"], [0, "&boxdR;"], [0, "&boxDr;"], [0, "&boxDR;"], [0, "&boxdL;"], [0, "&boxDl;"], [0, "&boxDL;"], [0, "&boxuR;"], [0, "&boxUr;"], [0, "&boxUR;"], [0, "&boxuL;"], [0, "&boxUl;"], [0, "&boxUL;"], [0, "&boxvR;"], [0, "&boxVr;"], [0, "&boxVR;"], [0, "&boxvL;"], [0, "&boxVl;"], [0, "&boxVL;"], [0, "&boxHd;"], [0, "&boxhD;"], [0, "&boxHD;"], [0, "&boxHu;"], [0, "&boxhU;"], [0, "&boxHU;"], [0, "&boxvH;"], [0, "&boxVh;"], [0, "&boxVH;"], [19, "&uhblk;"], [3, "&lhblk;"], [3, "&block;"], [8, "&blk14;"], [0, "&blk12;"], [0, "&blk34;"], [13, "&square;"], [8, "&blacksquare;"], [0, "&EmptyVerySmallSquare;"], [1, "&rect;"], [0, "&marker;"], [2, "&fltns;"], [1, "&bigtriangleup;"], [0, "&blacktriangle;"], [0, "&triangle;"], [2, "&blacktriangleright;"], [0, "&rtri;"], [3, "&bigtriangledown;"], [0, "&blacktriangledown;"], [0, "&dtri;"], [2, "&blacktriangleleft;"], [0, "&ltri;"], [6, "&loz;"], [0, "&cir;"], [32, "&tridot;"], [2, "&bigcirc;"], [8, "&ultri;"], [0, "&urtri;"], [0, "&lltri;"], [0, "&EmptySmallSquare;"], [0, "&FilledSmallSquare;"], [8, "&bigstar;"], [0, "&star;"], [7, "&phone;"], [49, "&female;"], [1, "&male;"], [29, "&spades;"], [2, "&clubs;"], [1, "&hearts;"], [0, "&diamondsuit;"], [3, "&sung;"], [2, "&flat;"], [0, "&natural;"], [0, "&sharp;"], [163, "&check;"], [3, "&cross;"], [8, "&malt;"], [21, "&sext;"], [33, "&VerticalSeparator;"], [25, "&lbbrk;"], [0, "&rbbrk;"], [84, "&bsolhsub;"], [0, "&suphsol;"], [28, "&LeftDoubleBracket;"], [0, "&RightDoubleBracket;"], [0, "&lang;"], [0, "&rang;"], [0, "&Lang;"], [0, "&Rang;"], [0, "&loang;"], [0, "&roang;"], [7, "&longleftarrow;"], [0, "&longrightarrow;"], [0, "&longleftrightarrow;"], [0, "&DoubleLongLeftArrow;"], [0, "&DoubleLongRightArrow;"], [0, "&DoubleLongLeftRightArrow;"], [1, "&longmapsto;"], [2, "&dzigrarr;"], [258, "&nvlArr;"], [0, "&nvrArr;"], [0, "&nvHarr;"], [0, "&Map;"], [6, "&lbarr;"], [0, "&bkarow;"], [0, "&lBarr;"], [0, "&dbkarow;"], [0, "&drbkarow;"], [0, "&DDotrahd;"], [0, "&UpArrowBar;"], [0, "&DownArrowBar;"], [2, "&Rarrtl;"], [2, "&latail;"], [0, "&ratail;"], [0, "&lAtail;"], [0, "&rAtail;"], [0, "&larrfs;"], [0, "&rarrfs;"], [0, "&larrbfs;"], [0, "&rarrbfs;"], [2, "&nwarhk;"], [0, "&nearhk;"], [0, "&hksearow;"], [0, "&hkswarow;"], [0, "&nwnear;"], [0, "&nesear;"], [0, "&seswar;"], [0, "&swnwar;"], [8, { v: "&rarrc;", n: 824, o: "&nrarrc;" }], [1, "&cudarrr;"], [0, "&ldca;"], [0, "&rdca;"], [0, "&cudarrl;"], [0, "&larrpl;"], [2, "&curarrm;"], [0, "&cularrp;"], [7, "&rarrpl;"], [2, "&harrcir;"], [0, "&Uarrocir;"], [0, "&lurdshar;"], [0, "&ldrushar;"], [2, "&LeftRightVector;"], [0, "&RightUpDownVector;"], [0, "&DownLeftRightVector;"], [0, "&LeftUpDownVector;"], [0, "&LeftVectorBar;"], [0, "&RightVectorBar;"], [0, "&RightUpVectorBar;"], [0, "&RightDownVectorBar;"], [0, "&DownLeftVectorBar;"], [0, "&DownRightVectorBar;"], [0, "&LeftUpVectorBar;"], [0, "&LeftDownVectorBar;"], [0, "&LeftTeeVector;"], [0, "&RightTeeVector;"], [0, "&RightUpTeeVector;"], [0, "&RightDownTeeVector;"], [0, "&DownLeftTeeVector;"], [0, "&DownRightTeeVector;"], [0, "&LeftUpTeeVector;"], [0, "&LeftDownTeeVector;"], [0, "&lHar;"], [0, "&uHar;"], [0, "&rHar;"], [0, "&dHar;"], [0, "&luruhar;"], [0, "&ldrdhar;"], [0, "&ruluhar;"], [0, "&rdldhar;"], [0, "&lharul;"], [0, "&llhard;"], [0, "&rharul;"], [0, "&lrhard;"], [0, "&udhar;"], [0, "&duhar;"], [0, "&RoundImplies;"], [0, "&erarr;"], [0, "&simrarr;"], [0, "&larrsim;"], [0, "&rarrsim;"], [0, "&rarrap;"], [0, "&ltlarr;"], [1, "&gtrarr;"], [0, "&subrarr;"], [1, "&suplarr;"], [0, "&lfisht;"], [0, "&rfisht;"], [0, "&ufisht;"], [0, "&dfisht;"], [5, "&lopar;"], [0, "&ropar;"], [4, "&lbrke;"], [0, "&rbrke;"], [0, "&lbrkslu;"], [0, "&rbrksld;"], [0, "&lbrksld;"], [0, "&rbrkslu;"], [0, "&langd;"], [0, "&rangd;"], [0, "&lparlt;"], [0, "&rpargt;"], [0, "&gtlPar;"], [0, "&ltrPar;"], [3, "&vzigzag;"], [1, "&vangrt;"], [0, "&angrtvbd;"], [6, "&ange;"], [0, "&range;"], [0, "&dwangle;"], [0, "&uwangle;"], [0, "&angmsdaa;"], [0, "&angmsdab;"], [0, "&angmsdac;"], [0, "&angmsdad;"], [0, "&angmsdae;"], [0, "&angmsdaf;"], [0, "&angmsdag;"], [0, "&angmsdah;"], [0, "&bemptyv;"], [0, "&demptyv;"], [0, "&cemptyv;"], [0, "&raemptyv;"], [0, "&laemptyv;"], [0, "&ohbar;"], [0, "&omid;"], [0, "&opar;"], [1, "&operp;"], [1, "&olcross;"], [0, "&odsold;"], [1, "&olcir;"], [0, "&ofcir;"], [0, "&olt;"], [0, "&ogt;"], [0, "&cirscir;"], [0, "&cirE;"], [0, "&solb;"], [0, "&bsolb;"], [3, "&boxbox;"], [3, "&trisb;"], [0, "&rtriltri;"], [0, { v: "&LeftTriangleBar;", n: 824, o: "&NotLeftTriangleBar;" }], [0, { v: "&RightTriangleBar;", n: 824, o: "&NotRightTriangleBar;" }], [11, "&iinfin;"], [0, "&infintie;"], [0, "&nvinfin;"], [4, "&eparsl;"], [0, "&smeparsl;"], [0, "&eqvparsl;"], [5, "&blacklozenge;"], [8, "&RuleDelayed;"], [1, "&dsol;"], [9, "&bigodot;"], [0, "&bigoplus;"], [0, "&bigotimes;"], [1, "&biguplus;"], [1, "&bigsqcup;"], [5, "&iiiint;"], [0, "&fpartint;"], [2, "&cirfnint;"], [0, "&awint;"], [0, "&rppolint;"], [0, "&scpolint;"], [0, "&npolint;"], [0, "&pointint;"], [0, "&quatint;"], [0, "&intlarhk;"], [10, "&pluscir;"], [0, "&plusacir;"], [0, "&simplus;"], [0, "&plusdu;"], [0, "&plussim;"], [0, "&plustwo;"], [1, "&mcomma;"], [0, "&minusdu;"], [2, "&loplus;"], [0, "&roplus;"], [0, "&Cross;"], [0, "&timesd;"], [0, "&timesbar;"], [1, "&smashp;"], [0, "&lotimes;"], [0, "&rotimes;"], [0, "&otimesas;"], [0, "&Otimes;"], [0, "&odiv;"], [0, "&triplus;"], [0, "&triminus;"], [0, "&tritime;"], [0, "&intprod;"], [2, "&amalg;"], [0, "&capdot;"], [1, "&ncup;"], [0, "&ncap;"], [0, "&capand;"], [0, "&cupor;"], [0, "&cupcap;"], [0, "&capcup;"], [0, "&cupbrcap;"], [0, "&capbrcup;"], [0, "&cupcup;"], [0, "&capcap;"], [0, "&ccups;"], [0, "&ccaps;"], [2, "&ccupssm;"], [2, "&And;"], [0, "&Or;"], [0, "&andand;"], [0, "&oror;"], [0, "&orslope;"], [0, "&andslope;"], [1, "&andv;"], [0, "&orv;"], [0, "&andd;"], [0, "&ord;"], [1, "&wedbar;"], [6, "&sdote;"], [3, "&simdot;"], [2, { v: "&congdot;", n: 824, o: "&ncongdot;" }], [0, "&easter;"], [0, "&apacir;"], [0, { v: "&apE;", n: 824, o: "&napE;" }], [0, "&eplus;"], [0, "&pluse;"], [0, "&Esim;"], [0, "&Colone;"], [0, "&Equal;"], [1, "&ddotseq;"], [0, "&equivDD;"], [0, "&ltcir;"], [0, "&gtcir;"], [0, "&ltquest;"], [0, "&gtquest;"], [0, { v: "&leqslant;", n: 824, o: "&nleqslant;" }], [0, { v: "&geqslant;", n: 824, o: "&ngeqslant;" }], [0, "&lesdot;"], [0, "&gesdot;"], [0, "&lesdoto;"], [0, "&gesdoto;"], [0, "&lesdotor;"], [0, "&gesdotol;"], [0, "&lap;"], [0, "&gap;"], [0, "&lne;"], [0, "&gne;"], [0, "&lnap;"], [0, "&gnap;"], [0, "&lEg;"], [0, "&gEl;"], [0, "&lsime;"], [0, "&gsime;"], [0, "&lsimg;"], [0, "&gsiml;"], [0, "&lgE;"], [0, "&glE;"], [0, "&lesges;"], [0, "&gesles;"], [0, "&els;"], [0, "&egs;"], [0, "&elsdot;"], [0, "&egsdot;"], [0, "&el;"], [0, "&eg;"], [2, "&siml;"], [0, "&simg;"], [0, "&simlE;"], [0, "&simgE;"], [0, { v: "&LessLess;", n: 824, o: "&NotNestedLessLess;" }], [0, { v: "&GreaterGreater;", n: 824, o: "&NotNestedGreaterGreater;" }], [1, "&glj;"], [0, "&gla;"], [0, "&ltcc;"], [0, "&gtcc;"], [0, "&lescc;"], [0, "&gescc;"], [0, "&smt;"], [0, "&lat;"], [0, { v: "&smte;", n: 65024, o: "&smtes;" }], [0, { v: "&late;", n: 65024, o: "&lates;" }], [0, "&bumpE;"], [0, { v: "&PrecedesEqual;", n: 824, o: "&NotPrecedesEqual;" }], [0, { v: "&sce;", n: 824, o: "&NotSucceedsEqual;" }], [2, "&prE;"], [0, "&scE;"], [0, "&precneqq;"], [0, "&scnE;"], [0, "&prap;"], [0, "&scap;"], [0, "&precnapprox;"], [0, "&scnap;"], [0, "&Pr;"], [0, "&Sc;"], [0, "&subdot;"], [0, "&supdot;"], [0, "&subplus;"], [0, "&supplus;"], [0, "&submult;"], [0, "&supmult;"], [0, "&subedot;"], [0, "&supedot;"], [0, { v: "&subE;", n: 824, o: "&nsubE;" }], [0, { v: "&supE;", n: 824, o: "&nsupE;" }], [0, "&subsim;"], [0, "&supsim;"], [2, { v: "&subnE;", n: 65024, o: "&varsubsetneqq;" }], [0, { v: "&supnE;", n: 65024, o: "&varsupsetneqq;" }], [2, "&csub;"], [0, "&csup;"], [0, "&csube;"], [0, "&csupe;"], [0, "&subsup;"], [0, "&supsub;"], [0, "&subsub;"], [0, "&supsup;"], [0, "&suphsub;"], [0, "&supdsub;"], [0, "&forkv;"], [0, "&topfork;"], [0, "&mlcp;"], [8, "&Dashv;"], [1, "&Vdashl;"], [0, "&Barv;"], [0, "&vBar;"], [0, "&vBarv;"], [1, "&Vbar;"], [0, "&Not;"], [0, "&bNot;"], [0, "&rnmid;"], [0, "&cirmid;"], [0, "&midcir;"], [0, "&topcir;"], [0, "&nhpar;"], [0, "&parsim;"], [9, { v: "&parsl;", n: 8421, o: "&nparsl;" }], [44343, { n: new Map(/* @__PURE__ */ restoreDiff([[56476, "&Ascr;"], [1, "&Cscr;"], [0, "&Dscr;"], [2, "&Gscr;"], [2, "&Jscr;"], [0, "&Kscr;"], [2, "&Nscr;"], [0, "&Oscr;"], [0, "&Pscr;"], [0, "&Qscr;"], [1, "&Sscr;"], [0, "&Tscr;"], [0, "&Uscr;"], [0, "&Vscr;"], [0, "&Wscr;"], [0, "&Xscr;"], [0, "&Yscr;"], [0, "&Zscr;"], [0, "&ascr;"], [0, "&bscr;"], [0, "&cscr;"], [0, "&dscr;"], [1, "&fscr;"], [1, "&hscr;"], [0, "&iscr;"], [0, "&jscr;"], [0, "&kscr;"], [0, "&lscr;"], [0, "&mscr;"], [0, "&nscr;"], [1, "&pscr;"], [0, "&qscr;"], [0, "&rscr;"], [0, "&sscr;"], [0, "&tscr;"], [0, "&uscr;"], [0, "&vscr;"], [0, "&wscr;"], [0, "&xscr;"], [0, "&yscr;"], [0, "&zscr;"], [52, "&Afr;"], [0, "&Bfr;"], [1, "&Dfr;"], [0, "&Efr;"], [0, "&Ffr;"], [0, "&Gfr;"], [2, "&Jfr;"], [0, "&Kfr;"], [0, "&Lfr;"], [0, "&Mfr;"], [0, "&Nfr;"], [0, "&Ofr;"], [0, "&Pfr;"], [0, "&Qfr;"], [1, "&Sfr;"], [0, "&Tfr;"], [0, "&Ufr;"], [0, "&Vfr;"], [0, "&Wfr;"], [0, "&Xfr;"], [0, "&Yfr;"], [1, "&afr;"], [0, "&bfr;"], [0, "&cfr;"], [0, "&dfr;"], [0, "&efr;"], [0, "&ffr;"], [0, "&gfr;"], [0, "&hfr;"], [0, "&ifr;"], [0, "&jfr;"], [0, "&kfr;"], [0, "&lfr;"], [0, "&mfr;"], [0, "&nfr;"], [0, "&ofr;"], [0, "&pfr;"], [0, "&qfr;"], [0, "&rfr;"], [0, "&sfr;"], [0, "&tfr;"], [0, "&ufr;"], [0, "&vfr;"], [0, "&wfr;"], [0, "&xfr;"], [0, "&yfr;"], [0, "&zfr;"], [0, "&Aopf;"], [0, "&Bopf;"], [1, "&Dopf;"], [0, "&Eopf;"], [0, "&Fopf;"], [0, "&Gopf;"], [1, "&Iopf;"], [0, "&Jopf;"], [0, "&Kopf;"], [0, "&Lopf;"], [0, "&Mopf;"], [1, "&Oopf;"], [3, "&Sopf;"], [0, "&Topf;"], [0, "&Uopf;"], [0, "&Vopf;"], [0, "&Wopf;"], [0, "&Xopf;"], [0, "&Yopf;"], [1, "&aopf;"], [0, "&bopf;"], [0, "&copf;"], [0, "&dopf;"], [0, "&eopf;"], [0, "&fopf;"], [0, "&gopf;"], [0, "&hopf;"], [0, "&iopf;"], [0, "&jopf;"], [0, "&kopf;"], [0, "&lopf;"], [0, "&mopf;"], [0, "&nopf;"], [0, "&oopf;"], [0, "&popf;"], [0, "&qopf;"], [0, "&ropf;"], [0, "&sopf;"], [0, "&topf;"], [0, "&uopf;"], [0, "&vopf;"], [0, "&wopf;"], [0, "&xopf;"], [0, "&yopf;"], [0, "&zopf;"]])) }], [8906, "&fflig;"], [0, "&filig;"], [0, "&fllig;"], [0, "&ffilig;"], [0, "&ffllig;"]]));
    }
  });

  // node_modules/entities/lib/escape.js
  var require_escape = __commonJS({
    "node_modules/entities/lib/escape.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.escapeText = exports.escapeAttribute = exports.escapeUTF8 = exports.escape = exports.encodeXML = exports.getCodePoint = exports.xmlReplacer = void 0;
      exports.xmlReplacer = /["&'<>$\x80-\uFFFF]/g;
      var xmlCodeMap = /* @__PURE__ */ new Map([
        [34, "&quot;"],
        [38, "&amp;"],
        [39, "&apos;"],
        [60, "&lt;"],
        [62, "&gt;"]
      ]);
      exports.getCodePoint = // eslint-disable-next-line @typescript-eslint/no-unnecessary-condition
      String.prototype.codePointAt != null ? function(str, index) {
        return str.codePointAt(index);
      } : (
        // http://mathiasbynens.be/notes/javascript-encoding#surrogate-formulae
        function(c, index) {
          return (c.charCodeAt(index) & 64512) === 55296 ? (c.charCodeAt(index) - 55296) * 1024 + c.charCodeAt(index + 1) - 56320 + 65536 : c.charCodeAt(index);
        }
      );
      function encodeXML(str) {
        var ret = "";
        var lastIdx = 0;
        var match;
        while ((match = exports.xmlReplacer.exec(str)) !== null) {
          var i = match.index;
          var char = str.charCodeAt(i);
          var next = xmlCodeMap.get(char);
          if (next !== void 0) {
            ret += str.substring(lastIdx, i) + next;
            lastIdx = i + 1;
          } else {
            ret += "".concat(str.substring(lastIdx, i), "&#x").concat((0, exports.getCodePoint)(str, i).toString(16), ";");
            lastIdx = exports.xmlReplacer.lastIndex += Number((char & 64512) === 55296);
          }
        }
        return ret + str.substr(lastIdx);
      }
      exports.encodeXML = encodeXML;
      exports.escape = encodeXML;
      function getEscaper(regex, map) {
        return function escape(data) {
          var match;
          var lastIdx = 0;
          var result = "";
          while (match = regex.exec(data)) {
            if (lastIdx !== match.index) {
              result += data.substring(lastIdx, match.index);
            }
            result += map.get(match[0].charCodeAt(0));
            lastIdx = match.index + 1;
          }
          return result + data.substring(lastIdx);
        };
      }
      exports.escapeUTF8 = getEscaper(/[&<>'"]/g, xmlCodeMap);
      exports.escapeAttribute = getEscaper(/["&\u00A0]/g, /* @__PURE__ */ new Map([
        [34, "&quot;"],
        [38, "&amp;"],
        [160, "&nbsp;"]
      ]));
      exports.escapeText = getEscaper(/[&<>\u00A0]/g, /* @__PURE__ */ new Map([
        [38, "&amp;"],
        [60, "&lt;"],
        [62, "&gt;"],
        [160, "&nbsp;"]
      ]));
    }
  });

  // node_modules/entities/lib/encode.js
  var require_encode = __commonJS({
    "node_modules/entities/lib/encode.js"(exports) {
      "use strict";
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.encodeNonAsciiHTML = exports.encodeHTML = void 0;
      var encode_html_js_1 = __importDefault(require_encode_html());
      var escape_js_1 = require_escape();
      var htmlReplacer = /[\t\n!-,./:-@[-`\f{-}$\x80-\uFFFF]/g;
      function encodeHTML(data) {
        return encodeHTMLTrieRe(htmlReplacer, data);
      }
      exports.encodeHTML = encodeHTML;
      function encodeNonAsciiHTML(data) {
        return encodeHTMLTrieRe(escape_js_1.xmlReplacer, data);
      }
      exports.encodeNonAsciiHTML = encodeNonAsciiHTML;
      function encodeHTMLTrieRe(regExp, str) {
        var ret = "";
        var lastIdx = 0;
        var match;
        while ((match = regExp.exec(str)) !== null) {
          var i = match.index;
          ret += str.substring(lastIdx, i);
          var char = str.charCodeAt(i);
          var next = encode_html_js_1.default.get(char);
          if (typeof next === "object") {
            if (i + 1 < str.length) {
              var nextChar = str.charCodeAt(i + 1);
              var value = typeof next.n === "number" ? next.n === nextChar ? next.o : void 0 : next.n.get(nextChar);
              if (value !== void 0) {
                ret += value;
                lastIdx = regExp.lastIndex += 1;
                continue;
              }
            }
            next = next.v;
          }
          if (next !== void 0) {
            ret += next;
            lastIdx = i + 1;
          } else {
            var cp = (0, escape_js_1.getCodePoint)(str, i);
            ret += "&#x".concat(cp.toString(16), ";");
            lastIdx = regExp.lastIndex += Number(cp !== char);
          }
        }
        return ret + str.substr(lastIdx);
      }
    }
  });

  // node_modules/entities/lib/index.js
  var require_lib = __commonJS({
    "node_modules/entities/lib/index.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.decodeXMLStrict = exports.decodeHTML5Strict = exports.decodeHTML4Strict = exports.decodeHTML5 = exports.decodeHTML4 = exports.decodeHTMLAttribute = exports.decodeHTMLStrict = exports.decodeHTML = exports.decodeXML = exports.DecodingMode = exports.EntityDecoder = exports.encodeHTML5 = exports.encodeHTML4 = exports.encodeNonAsciiHTML = exports.encodeHTML = exports.escapeText = exports.escapeAttribute = exports.escapeUTF8 = exports.escape = exports.encodeXML = exports.encode = exports.decodeStrict = exports.decode = exports.EncodingMode = exports.EntityLevel = void 0;
      var decode_js_1 = require_decode();
      var encode_js_1 = require_encode();
      var escape_js_1 = require_escape();
      var EntityLevel;
      (function(EntityLevel2) {
        EntityLevel2[EntityLevel2["XML"] = 0] = "XML";
        EntityLevel2[EntityLevel2["HTML"] = 1] = "HTML";
      })(EntityLevel = exports.EntityLevel || (exports.EntityLevel = {}));
      var EncodingMode;
      (function(EncodingMode2) {
        EncodingMode2[EncodingMode2["UTF8"] = 0] = "UTF8";
        EncodingMode2[EncodingMode2["ASCII"] = 1] = "ASCII";
        EncodingMode2[EncodingMode2["Extensive"] = 2] = "Extensive";
        EncodingMode2[EncodingMode2["Attribute"] = 3] = "Attribute";
        EncodingMode2[EncodingMode2["Text"] = 4] = "Text";
      })(EncodingMode = exports.EncodingMode || (exports.EncodingMode = {}));
      function decode(data, options) {
        if (options === void 0) {
          options = EntityLevel.XML;
        }
        var level = typeof options === "number" ? options : options.level;
        if (level === EntityLevel.HTML) {
          var mode = typeof options === "object" ? options.mode : void 0;
          return (0, decode_js_1.decodeHTML)(data, mode);
        }
        return (0, decode_js_1.decodeXML)(data);
      }
      exports.decode = decode;
      function decodeStrict(data, options) {
        var _a;
        if (options === void 0) {
          options = EntityLevel.XML;
        }
        var opts = typeof options === "number" ? { level: options } : options;
        (_a = opts.mode) !== null && _a !== void 0 ? _a : opts.mode = decode_js_1.DecodingMode.Strict;
        return decode(data, opts);
      }
      exports.decodeStrict = decodeStrict;
      function encode(data, options) {
        if (options === void 0) {
          options = EntityLevel.XML;
        }
        var opts = typeof options === "number" ? { level: options } : options;
        if (opts.mode === EncodingMode.UTF8)
          return (0, escape_js_1.escapeUTF8)(data);
        if (opts.mode === EncodingMode.Attribute)
          return (0, escape_js_1.escapeAttribute)(data);
        if (opts.mode === EncodingMode.Text)
          return (0, escape_js_1.escapeText)(data);
        if (opts.level === EntityLevel.HTML) {
          if (opts.mode === EncodingMode.ASCII) {
            return (0, encode_js_1.encodeNonAsciiHTML)(data);
          }
          return (0, encode_js_1.encodeHTML)(data);
        }
        return (0, escape_js_1.encodeXML)(data);
      }
      exports.encode = encode;
      var escape_js_2 = require_escape();
      Object.defineProperty(exports, "encodeXML", { enumerable: true, get: function() {
        return escape_js_2.encodeXML;
      } });
      Object.defineProperty(exports, "escape", { enumerable: true, get: function() {
        return escape_js_2.escape;
      } });
      Object.defineProperty(exports, "escapeUTF8", { enumerable: true, get: function() {
        return escape_js_2.escapeUTF8;
      } });
      Object.defineProperty(exports, "escapeAttribute", { enumerable: true, get: function() {
        return escape_js_2.escapeAttribute;
      } });
      Object.defineProperty(exports, "escapeText", { enumerable: true, get: function() {
        return escape_js_2.escapeText;
      } });
      var encode_js_2 = require_encode();
      Object.defineProperty(exports, "encodeHTML", { enumerable: true, get: function() {
        return encode_js_2.encodeHTML;
      } });
      Object.defineProperty(exports, "encodeNonAsciiHTML", { enumerable: true, get: function() {
        return encode_js_2.encodeNonAsciiHTML;
      } });
      Object.defineProperty(exports, "encodeHTML4", { enumerable: true, get: function() {
        return encode_js_2.encodeHTML;
      } });
      Object.defineProperty(exports, "encodeHTML5", { enumerable: true, get: function() {
        return encode_js_2.encodeHTML;
      } });
      var decode_js_2 = require_decode();
      Object.defineProperty(exports, "EntityDecoder", { enumerable: true, get: function() {
        return decode_js_2.EntityDecoder;
      } });
      Object.defineProperty(exports, "DecodingMode", { enumerable: true, get: function() {
        return decode_js_2.DecodingMode;
      } });
      Object.defineProperty(exports, "decodeXML", { enumerable: true, get: function() {
        return decode_js_2.decodeXML;
      } });
      Object.defineProperty(exports, "decodeHTML", { enumerable: true, get: function() {
        return decode_js_2.decodeHTML;
      } });
      Object.defineProperty(exports, "decodeHTMLStrict", { enumerable: true, get: function() {
        return decode_js_2.decodeHTMLStrict;
      } });
      Object.defineProperty(exports, "decodeHTMLAttribute", { enumerable: true, get: function() {
        return decode_js_2.decodeHTMLAttribute;
      } });
      Object.defineProperty(exports, "decodeHTML4", { enumerable: true, get: function() {
        return decode_js_2.decodeHTML;
      } });
      Object.defineProperty(exports, "decodeHTML5", { enumerable: true, get: function() {
        return decode_js_2.decodeHTML;
      } });
      Object.defineProperty(exports, "decodeHTML4Strict", { enumerable: true, get: function() {
        return decode_js_2.decodeHTMLStrict;
      } });
      Object.defineProperty(exports, "decodeHTML5Strict", { enumerable: true, get: function() {
        return decode_js_2.decodeHTMLStrict;
      } });
      Object.defineProperty(exports, "decodeXMLStrict", { enumerable: true, get: function() {
        return decode_js_2.decodeXML;
      } });
    }
  });

  // node_modules/linkify-it/build/index.cjs.js
  var require_index_cjs3 = __commonJS({
    "node_modules/linkify-it/build/index.cjs.js"(exports, module) {
      "use strict";
      var uc_micro = require_index_cjs2();
      function reFactory(opts) {
        const re = {};
        opts = opts || {};
        re.src_Any = uc_micro.Any.source;
        re.src_Cc = uc_micro.Cc.source;
        re.src_Z = uc_micro.Z.source;
        re.src_P = uc_micro.P.source;
        re.src_ZPCc = [re.src_Z, re.src_P, re.src_Cc].join("|");
        re.src_ZCc = [re.src_Z, re.src_Cc].join("|");
        const text_separators = "[><\uFF5C]";
        re.src_pseudo_letter = `(?:(?!${text_separators}|${re.src_ZPCc})${re.src_Any})`;
        re.src_ip4 = "(?:(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)";
        re.src_auth = `(?:(?:(?!${re.src_ZCc}|[@/\\[\\]()]).){1,50}@)?`;
        re.src_port = "(?::(?:6(?:[0-4]\\d{3}|5(?:[0-4]\\d{2}|5(?:[0-2]\\d|3[0-5])))|[1-5]?\\d{1,4}))?";
        re.src_host_terminator = `(?=$|${text_separators}|${re.src_ZPCc})(?!${opts["---"] ? "-(?!--)|" : "-|"}_|:\\d|\\.-|\\.(?!$|${re.src_ZPCc}))`;
        re.src_path = `(?:[/?#](?:(?!${re.src_ZCc}|${text_separators}|[()[\\]{}.,"'?!\\-;]).|\\[(?:(?!${re.src_ZCc}|\\]).)*\\]|\\((?:(?!${re.src_ZCc}|[)]).)*\\)|\\{(?:(?!${re.src_ZCc}|[}]).)*\\}|\\"(?:(?!${re.src_ZCc}|["]).)+\\"|\\'(?:(?!${re.src_ZCc}|[']).)+\\'|\\'(?=${re.src_pseudo_letter}|[-])|\\.{2,}[a-zA-Z0-9%/&]|\\.(?!${re.src_ZCc}|[.]|$)|` + (opts["---"] ? "\\-(?!--(?:[^-]|$))(?:-*)|" : "\\-+|") + // allow `,,,` in paths
        `,(?!${re.src_ZCc}|$)|;(?!${re.src_ZCc}|$)|\\!+(?!${re.src_ZCc}|[!]|$)|\\?(?!${re.src_ZCc}|[?]|$))+|\\/)?`;
        re.src_email_name = '[\\-;:&=\\+\\$,\\.a-zA-Z0-9_][\\-;:&=\\+\\$,\\"\\.a-zA-Z0-9_]{0,63}';
        re.src_xn = "xn--[a-z0-9\\-]{1,59}";
        re.src_domain_root = // Allow letters & digits (http://test1)
        "(?:" + re.src_xn + `|${re.src_pseudo_letter}{1,63})`;
        re.src_domain = // The last alternative already covers punycode labels. A separate
        // `xn--` branch would cause exponential backtracking.
        `(?:(?:${re.src_pseudo_letter})|(?:${re.src_pseudo_letter}(?:-|${re.src_pseudo_letter}){0,61}${re.src_pseudo_letter}))`;
        re.src_host = `(?:(?:(?:(?:${re.src_domain})\\.)*${re.src_domain}))`;
        re.tpl_host_fuzzy = "(?:" + re.src_ip4 + `|(?:(?:(?:${re.src_domain})\\.)+(?:%TLDS%)))`;
        re.tpl_host_no_ip_fuzzy = `(?:(?:(?:${re.src_domain})\\.)+(?:%TLDS%))`;
        re.src_host_strict = re.src_host + re.src_host_terminator;
        re.tpl_host_fuzzy_strict = re.tpl_host_fuzzy + re.src_host_terminator;
        re.src_host_port_strict = re.src_host + re.src_port + re.src_host_terminator;
        re.tpl_host_port_fuzzy_strict = re.tpl_host_fuzzy + re.src_port + re.src_host_terminator;
        re.tpl_host_port_no_ip_fuzzy_strict = re.tpl_host_no_ip_fuzzy + re.src_port + re.src_host_terminator;
        re.tpl_host_fuzzy_test = `localhost|www\\.|\\.\\d{1,3}\\.|(?:\\.(?:%TLDS%)(?:${re.src_ZPCc}|>|$))`;
        re.tpl_email_fuzzy = `(^|${text_separators}|"|\\(|${re.src_ZCc})(${re.src_email_name}@${re.tpl_host_fuzzy_strict})`;
        re.tpl_link_fuzzy = // Fuzzy link can't be prepended with .:/\- and non punctuation.
        // but can start with > (markdown blockquote)
        `(^|(?![.:/\\-_@])(?:[$+<=>^\`|\uFF5C]|${re.src_ZPCc}))((?![$+<=>^\`|\uFF5C])${re.tpl_host_port_fuzzy_strict}${re.src_path})`;
        re.tpl_link_no_ip_fuzzy = // Fuzzy link can't be prepended with .:/\- and non punctuation.
        // but can start with > (markdown blockquote)
        `(^|(?![.:/\\-_@])(?:[$+<=>^\`|\uFF5C]|${re.src_ZPCc}))((?![$+<=>^\`|\uFF5C])${re.tpl_host_port_no_ip_fuzzy_strict}${re.src_path})`;
        return re;
      }
      function assign(obj) {
        const sources = Array.prototype.slice.call(arguments, 1);
        sources.forEach(function(source) {
          if (!source) {
            return;
          }
          Object.keys(source).forEach(function(key) {
            obj[key] = source[key];
          });
        });
        return obj;
      }
      function _class(obj) {
        return Object.prototype.toString.call(obj);
      }
      function isString(obj) {
        return _class(obj) === "[object String]";
      }
      function isObject(obj) {
        return _class(obj) === "[object Object]";
      }
      function isRegExp(obj) {
        return _class(obj) === "[object RegExp]";
      }
      function isFunction(obj) {
        return _class(obj) === "[object Function]";
      }
      function escapeRE(str) {
        return str.replace(/[.?*+^$[\]\\(){}|-]/g, "\\$&");
      }
      var defaultOptions = {
        fuzzyLink: true,
        fuzzyEmail: true,
        fuzzyIP: false
      };
      function isOptionsObj(obj) {
        return Object.keys(obj || {}).reduce(function(acc, k) {
          return acc || defaultOptions.hasOwnProperty(k);
        }, false);
      }
      var defaultSchemas = {
        "http:": {
          validate: function(text, pos, self2) {
            const tail = text.slice(pos);
            if (!self2.re.http) {
              self2.re.http = new RegExp(
                `^\\/\\/${self2.re.src_auth}${self2.re.src_host_port_strict}${self2.re.src_path}`,
                "i"
              );
            }
            if (self2.re.http.test(tail)) {
              return tail.match(self2.re.http)[0].length;
            }
            return 0;
          }
        },
        "https:": "http:",
        "ftp:": "http:",
        "//": {
          validate: function(text, pos, self2) {
            if (pos >= 3 && (text[pos - 3] === ":" || text[pos - 3] === "/")) {
              return 0;
            }
            const tail = text.slice(pos);
            if (!self2.re.no_http) {
              self2.re.no_http = new RegExp(
                "^" + self2.re.src_auth + // Don't allow single-level domains, because of false positives like '//test'
                // with code comments
                `(?:localhost|(?:(?:${self2.re.src_domain})\\.)+${self2.re.src_domain_root})` + self2.re.src_port + self2.re.src_host_terminator + self2.re.src_path,
                "i"
              );
            }
            if (self2.re.no_http.test(tail)) {
              return tail.match(self2.re.no_http)[0].length;
            }
            return 0;
          }
        },
        "mailto:": {
          validate: function(text, pos, self2) {
            const tail = text.slice(pos);
            if (!self2.re.mailto) {
              self2.re.mailto = new RegExp(
                `^${self2.re.src_email_name}@${self2.re.src_host_strict}`,
                "i"
              );
            }
            if (self2.re.mailto.test(tail)) {
              return tail.match(self2.re.mailto)[0].length;
            }
            return 0;
          }
        }
      };
      var tlds_2ch_src_re = "a[cdefgilmnoqrstuwxz]|b[abdefghijmnorstvwyz]|c[acdfghiklmnoruvwxyz]|d[ejkmoz]|e[cegrstu]|f[ijkmor]|g[abdefghilmnpqrstuwy]|h[kmnrtu]|i[delmnoqrst]|j[emop]|k[eghimnprwyz]|l[abcikrstuvy]|m[acdeghklmnopqrstuvwxyz]|n[acefgilopruz]|om|p[aefghklmnrstwy]|qa|r[eosuw]|s[abcdeghijklmnortuvxyz]|t[cdfghjklmnortvwz]|u[agksyz]|v[aceginu]|w[fs]|y[et]|z[amw]";
      var tlds_default = "biz|com|edu|gov|net|org|pro|web|xxx|aero|asia|coop|info|museum|name|shop|\u0440\u0444".split("|");
      function createValidator(re) {
        return function(text, pos) {
          const tail = text.slice(pos);
          if (re.test(tail)) {
            return tail.match(re)[0].length;
          }
          return 0;
        };
      }
      function createNormalizer() {
        return function(match, self2) {
          self2.normalize(match);
        };
      }
      function compile(self2) {
        const re = self2.re = reFactory(self2.__opts__);
        const tlds = self2.__tlds__.slice();
        self2.onCompile();
        if (!self2.__tlds_replaced__) {
          tlds.push(tlds_2ch_src_re);
        }
        tlds.push(re.src_xn);
        re.src_tlds = tlds.join("|");
        function untpl(tpl) {
          return tpl.replace("%TLDS%", re.src_tlds);
        }
        re.email_fuzzy = RegExp(untpl(re.tpl_email_fuzzy), "i");
        re.email_fuzzy_global = RegExp(untpl(re.tpl_email_fuzzy), "ig");
        re.link_fuzzy = RegExp(untpl(re.tpl_link_fuzzy), "i");
        re.link_fuzzy_global = RegExp(untpl(re.tpl_link_fuzzy), "ig");
        re.link_no_ip_fuzzy = RegExp(untpl(re.tpl_link_no_ip_fuzzy), "i");
        re.link_no_ip_fuzzy_global = RegExp(untpl(re.tpl_link_no_ip_fuzzy), "ig");
        re.host_fuzzy_test = RegExp(untpl(re.tpl_host_fuzzy_test), "i");
        const aliases = [];
        self2.__compiled__ = {};
        function schemaError(name, val) {
          throw new Error(`(LinkifyIt) Invalid schema "${name}": ${val}`);
        }
        Object.keys(self2.__schemas__).forEach(function(name) {
          const val = self2.__schemas__[name];
          if (val === null) {
            return;
          }
          const compiled = { validate: null, link: null };
          self2.__compiled__[name] = compiled;
          if (isObject(val)) {
            if (isRegExp(val.validate)) {
              compiled.validate = createValidator(val.validate);
            } else if (isFunction(val.validate)) {
              compiled.validate = val.validate;
            } else {
              schemaError(name, val);
            }
            if (isFunction(val.normalize)) {
              compiled.normalize = val.normalize;
            } else if (!val.normalize) {
              compiled.normalize = createNormalizer();
            } else {
              schemaError(name, val);
            }
            return;
          }
          if (isString(val)) {
            aliases.push(name);
            return;
          }
          schemaError(name, val);
        });
        aliases.forEach(function(alias) {
          if (!self2.__compiled__[self2.__schemas__[alias]]) {
            return;
          }
          self2.__compiled__[alias].validate = self2.__compiled__[self2.__schemas__[alias]].validate;
          self2.__compiled__[alias].normalize = self2.__compiled__[self2.__schemas__[alias]].normalize;
        });
        self2.__compiled__[""] = { validate: null, normalize: createNormalizer() };
        const slist = Object.keys(self2.__compiled__).filter(function(name) {
          return name.length > 0 && self2.__compiled__[name];
        }).map(escapeRE).join("|");
        self2.re.schema_test = RegExp(`(^|(?!_)(?:[><\uFF5C]|${re.src_ZPCc}))(${slist})`, "i");
        self2.re.schema_search = RegExp(`(^|(?!_)(?:[><\uFF5C]|${re.src_ZPCc}))(${slist})`, "ig");
        self2.re.schema_at_start = RegExp(`^${self2.re.schema_search.source}`, "i");
        self2.re.pretest = RegExp(
          `(${self2.re.schema_test.source})|(${self2.re.host_fuzzy_test.source})|@`,
          "i"
        );
      }
      function Match(text, schema, index, lastIndex) {
        const raw = text.slice(index, lastIndex);
        this.schema = schema.toLowerCase();
        this.index = index;
        this.lastIndex = lastIndex;
        this.raw = raw;
        this.text = raw;
        this.url = raw;
      }
      function LinkifyIt(schemas, options) {
        if (!(this instanceof LinkifyIt)) {
          return new LinkifyIt(schemas, options);
        }
        if (!options) {
          if (isOptionsObj(schemas)) {
            options = schemas;
            schemas = {};
          }
        }
        this.__opts__ = assign({}, defaultOptions, options);
        this.__schemas__ = assign({}, defaultSchemas, schemas);
        this.__compiled__ = {};
        this.__tlds__ = tlds_default;
        this.__tlds_replaced__ = false;
        this.re = {};
        compile(this);
      }
      LinkifyIt.prototype.add = function add(schema, definition) {
        this.__schemas__[schema] = definition;
        compile(this);
        return this;
      };
      LinkifyIt.prototype.set = function set(options) {
        this.__opts__ = assign(this.__opts__, options);
        return this;
      };
      LinkifyIt.prototype.test = function test(text) {
        if (!text.length) {
          return false;
        }
        let m, re;
        if (this.re.schema_test.test(text)) {
          re = this.re.schema_search;
          re.lastIndex = 0;
          while ((m = re.exec(text)) !== null) {
            if (this.testSchemaAt(text, m[2], re.lastIndex)) {
              return true;
            }
          }
        }
        if (this.__opts__.fuzzyLink && this.__compiled__["http:"]) {
          if (text.search(this.re.host_fuzzy_test) >= 0) {
            if (text.match(this.__opts__.fuzzyIP ? this.re.link_fuzzy : this.re.link_no_ip_fuzzy) !== null) {
              return true;
            }
          }
        }
        if (this.__opts__.fuzzyEmail && this.__compiled__["mailto:"]) {
          if (text.indexOf("@") >= 0) {
            if (text.match(this.re.email_fuzzy) !== null) {
              return true;
            }
          }
        }
        return false;
      };
      LinkifyIt.prototype.pretest = function pretest(text) {
        return this.re.pretest.test(text);
      };
      LinkifyIt.prototype.testSchemaAt = function testSchemaAt(text, schema, pos) {
        if (!this.__compiled__[schema.toLowerCase()]) {
          return 0;
        }
        return this.__compiled__[schema.toLowerCase()].validate(text, pos, this);
      };
      LinkifyIt.prototype.match = function match(text) {
        const result = [];
        const type_schemed = [];
        const type_fuzzy_link = [];
        const type_fuzzy_email = [];
        let m, len, re;
        function choose(a, b) {
          if (!a) {
            return b;
          }
          if (!b) {
            return a;
          }
          if (a.index !== b.index) {
            return a.index < b.index ? a : b;
          }
          return a.lastIndex >= b.lastIndex ? a : b;
        }
        if (!text.length) {
          return null;
        }
        if (this.re.schema_test.test(text)) {
          re = this.re.schema_search;
          re.lastIndex = 0;
          while ((m = re.exec(text)) !== null) {
            len = this.testSchemaAt(text, m[2], re.lastIndex);
            if (len) {
              type_schemed.push({
                schema: m[2],
                index: m.index + m[1].length,
                lastIndex: m.index + m[0].length + len
              });
            }
          }
        }
        if (this.__opts__.fuzzyLink && this.__compiled__["http:"]) {
          re = this.__opts__.fuzzyIP ? this.re.link_fuzzy_global : this.re.link_no_ip_fuzzy_global;
          re.lastIndex = 0;
          while ((m = re.exec(text)) !== null) {
            type_fuzzy_link.push({
              schema: "",
              index: m.index + m[1].length,
              lastIndex: m.index + m[0].length
            });
          }
        }
        if (this.__opts__.fuzzyEmail && this.__compiled__["mailto:"]) {
          re = this.re.email_fuzzy_global;
          re.lastIndex = 0;
          while ((m = re.exec(text)) !== null) {
            type_fuzzy_email.push({
              schema: "mailto:",
              index: m.index + m[1].length,
              lastIndex: m.index + m[0].length
            });
          }
        }
        const indexes = [0, 0, 0];
        let lastIndex = 0;
        for (; ; ) {
          const candidates = [
            type_schemed[indexes[0]],
            type_fuzzy_email[indexes[1]],
            type_fuzzy_link[indexes[2]]
          ];
          const candidate = choose(choose(candidates[0], candidates[1]), candidates[2]);
          if (!candidate) {
            break;
          }
          if (candidate === candidates[0]) {
            indexes[0]++;
          } else if (candidate === candidates[1]) {
            indexes[1]++;
          } else {
            indexes[2]++;
          }
          if (candidate.index < lastIndex) {
            continue;
          }
          const match2 = new Match(text, candidate.schema, candidate.index, candidate.lastIndex);
          this.__compiled__[match2.schema].normalize(match2, this);
          result.push(match2);
          lastIndex = candidate.lastIndex;
        }
        if (result.length) {
          return result;
        }
        return null;
      };
      LinkifyIt.prototype.matchAtStart = function matchAtStart(text) {
        if (!text.length) return null;
        const m = this.re.schema_at_start.exec(text);
        if (!m) return null;
        const len = this.testSchemaAt(text, m[2], m[0].length);
        if (!len) return null;
        const match = new Match(text, m[2], m.index + m[1].length, m.index + m[0].length + len);
        this.__compiled__[match.schema].normalize(match, this);
        return match;
      };
      LinkifyIt.prototype.tlds = function tlds(list, keepOld) {
        list = Array.isArray(list) ? list : [list];
        if (!keepOld) {
          this.__tlds__ = list.slice();
          this.__tlds_replaced__ = true;
          compile(this);
          return this;
        }
        this.__tlds__ = this.__tlds__.concat(list).sort().filter(function(el, idx, arr) {
          return el !== arr[idx - 1];
        }).reverse();
        compile(this);
        return this;
      };
      LinkifyIt.prototype.normalize = function normalize(match) {
        if (!match.schema) {
          match.url = `http://${match.url}`;
        }
        if (match.schema === "mailto:" && !/^mailto:/i.test(match.url)) {
          match.url = `mailto:${match.url}`;
        }
      };
      LinkifyIt.prototype.onCompile = function onCompile() {
      };
      module.exports = LinkifyIt;
    }
  });

  // node_modules/punycode.js/punycode.js
  var require_punycode = __commonJS({
    "node_modules/punycode.js/punycode.js"(exports, module) {
      "use strict";
      var maxInt = 2147483647;
      var base = 36;
      var tMin = 1;
      var tMax = 26;
      var skew = 38;
      var damp = 700;
      var initialBias = 72;
      var initialN = 128;
      var delimiter = "-";
      var regexPunycode = /^xn--/;
      var regexNonASCII = /[^\0-\x7F]/;
      var regexSeparators = /[\x2E\u3002\uFF0E\uFF61]/g;
      var errors = {
        "overflow": "Overflow: input needs wider integers to process",
        "not-basic": "Illegal input >= 0x80 (not a basic code point)",
        "invalid-input": "Invalid input"
      };
      var baseMinusTMin = base - tMin;
      var floor = Math.floor;
      var stringFromCharCode = String.fromCharCode;
      function error(type) {
        throw new RangeError(errors[type]);
      }
      function map(array, callback) {
        const result = [];
        let length = array.length;
        while (length--) {
          result[length] = callback(array[length]);
        }
        return result;
      }
      function mapDomain(domain, callback) {
        const parts = domain.split("@");
        let result = "";
        if (parts.length > 1) {
          result = parts[0] + "@";
          domain = parts[1];
        }
        domain = domain.replace(regexSeparators, ".");
        const labels = domain.split(".");
        const encoded = map(labels, callback).join(".");
        return result + encoded;
      }
      function ucs2decode(string) {
        const output = [];
        let counter = 0;
        const length = string.length;
        while (counter < length) {
          const value = string.charCodeAt(counter++);
          if (value >= 55296 && value <= 56319 && counter < length) {
            const extra = string.charCodeAt(counter++);
            if ((extra & 64512) == 56320) {
              output.push(((value & 1023) << 10) + (extra & 1023) + 65536);
            } else {
              output.push(value);
              counter--;
            }
          } else {
            output.push(value);
          }
        }
        return output;
      }
      var ucs2encode = (codePoints) => String.fromCodePoint(...codePoints);
      var basicToDigit = function(codePoint) {
        if (codePoint >= 48 && codePoint < 58) {
          return 26 + (codePoint - 48);
        }
        if (codePoint >= 65 && codePoint < 91) {
          return codePoint - 65;
        }
        if (codePoint >= 97 && codePoint < 123) {
          return codePoint - 97;
        }
        return base;
      };
      var digitToBasic = function(digit, flag) {
        return digit + 22 + 75 * (digit < 26) - ((flag != 0) << 5);
      };
      var adapt = function(delta, numPoints, firstTime) {
        let k = 0;
        delta = firstTime ? floor(delta / damp) : delta >> 1;
        delta += floor(delta / numPoints);
        for (; delta > baseMinusTMin * tMax >> 1; k += base) {
          delta = floor(delta / baseMinusTMin);
        }
        return floor(k + (baseMinusTMin + 1) * delta / (delta + skew));
      };
      var decode = function(input) {
        const output = [];
        const inputLength = input.length;
        let i = 0;
        let n = initialN;
        let bias = initialBias;
        let basic = input.lastIndexOf(delimiter);
        if (basic < 0) {
          basic = 0;
        }
        for (let j = 0; j < basic; ++j) {
          if (input.charCodeAt(j) >= 128) {
            error("not-basic");
          }
          output.push(input.charCodeAt(j));
        }
        for (let index = basic > 0 ? basic + 1 : 0; index < inputLength; ) {
          const oldi = i;
          for (let w = 1, k = base; ; k += base) {
            if (index >= inputLength) {
              error("invalid-input");
            }
            const digit = basicToDigit(input.charCodeAt(index++));
            if (digit >= base) {
              error("invalid-input");
            }
            if (digit > floor((maxInt - i) / w)) {
              error("overflow");
            }
            i += digit * w;
            const t = k <= bias ? tMin : k >= bias + tMax ? tMax : k - bias;
            if (digit < t) {
              break;
            }
            const baseMinusT = base - t;
            if (w > floor(maxInt / baseMinusT)) {
              error("overflow");
            }
            w *= baseMinusT;
          }
          const out = output.length + 1;
          bias = adapt(i - oldi, out, oldi == 0);
          if (floor(i / out) > maxInt - n) {
            error("overflow");
          }
          n += floor(i / out);
          i %= out;
          output.splice(i++, 0, n);
        }
        return String.fromCodePoint(...output);
      };
      var encode = function(input) {
        const output = [];
        input = ucs2decode(input);
        const inputLength = input.length;
        let n = initialN;
        let delta = 0;
        let bias = initialBias;
        for (const currentValue of input) {
          if (currentValue < 128) {
            output.push(stringFromCharCode(currentValue));
          }
        }
        const basicLength = output.length;
        let handledCPCount = basicLength;
        if (basicLength) {
          output.push(delimiter);
        }
        while (handledCPCount < inputLength) {
          let m = maxInt;
          for (const currentValue of input) {
            if (currentValue >= n && currentValue < m) {
              m = currentValue;
            }
          }
          const handledCPCountPlusOne = handledCPCount + 1;
          if (m - n > floor((maxInt - delta) / handledCPCountPlusOne)) {
            error("overflow");
          }
          delta += (m - n) * handledCPCountPlusOne;
          n = m;
          for (const currentValue of input) {
            if (currentValue < n && ++delta > maxInt) {
              error("overflow");
            }
            if (currentValue === n) {
              let q = delta;
              for (let k = base; ; k += base) {
                const t = k <= bias ? tMin : k >= bias + tMax ? tMax : k - bias;
                if (q < t) {
                  break;
                }
                const qMinusT = q - t;
                const baseMinusT = base - t;
                output.push(
                  stringFromCharCode(digitToBasic(t + qMinusT % baseMinusT, 0))
                );
                q = floor(qMinusT / baseMinusT);
              }
              output.push(stringFromCharCode(digitToBasic(q, 0)));
              bias = adapt(delta, handledCPCountPlusOne, handledCPCount === basicLength);
              delta = 0;
              ++handledCPCount;
            }
          }
          ++delta;
          ++n;
        }
        return output.join("");
      };
      var toUnicode = function(input) {
        return mapDomain(input, function(string) {
          return regexPunycode.test(string) ? decode(string.slice(4).toLowerCase()) : string;
        });
      };
      var toASCII = function(input) {
        return mapDomain(input, function(string) {
          return regexNonASCII.test(string) ? "xn--" + encode(string) : string;
        });
      };
      var punycode = {
        /**
         * A string representing the current Punycode.js version number.
         * @memberOf punycode
         * @type String
         */
        "version": "2.3.1",
        /**
         * An object of methods to convert from JavaScript's internal character
         * representation (UCS-2) to Unicode code points, and back.
         * @see <https://mathiasbynens.be/notes/javascript-encoding>
         * @memberOf punycode
         * @type Object
         */
        "ucs2": {
          "decode": ucs2decode,
          "encode": ucs2encode
        },
        "decode": decode,
        "encode": encode,
        "toASCII": toASCII,
        "toUnicode": toUnicode
      };
      module.exports = punycode;
    }
  });

  // node_modules/markdown-it/dist/index.cjs.js
  var require_index_cjs4 = __commonJS({
    "node_modules/markdown-it/dist/index.cjs.js"(exports, module) {
      var __create = Object.create;
      var __defProp = Object.defineProperty;
      var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
      var __getOwnPropNames2 = Object.getOwnPropertyNames;
      var __getProtoOf = Object.getPrototypeOf;
      var __hasOwnProp = Object.prototype.hasOwnProperty;
      var __exportAll = (all, no_symbols) => {
        let target = {};
        for (var name in all) __defProp(target, name, {
          get: all[name],
          enumerable: true
        });
        if (!no_symbols) __defProp(target, Symbol.toStringTag, { value: "Module" });
        return target;
      };
      var __copyProps = (to, from, except, desc) => {
        if (from && typeof from === "object" || typeof from === "function") for (var keys = __getOwnPropNames2(from), i = 0, n = keys.length, key; i < n; i++) {
          key = keys[i];
          if (!__hasOwnProp.call(to, key) && key !== except) __defProp(to, key, {
            get: ((k) => from[k]).bind(null, key),
            enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable
          });
        }
        return to;
      };
      var __toESM = (mod, isNodeMode, target) => (target = mod != null ? __create(__getProtoOf(mod)) : {}, __copyProps(isNodeMode || !mod || !mod.__esModule ? __defProp(target, "default", {
        value: mod,
        enumerable: true
      }) : target, mod));
      var mdurl = require_index_cjs();
      mdurl = __toESM(mdurl, 1);
      var uc_micro = require_index_cjs2();
      uc_micro = __toESM(uc_micro, 1);
      var entities = require_lib();
      var linkify_it = require_index_cjs3();
      linkify_it = __toESM(linkify_it, 1);
      var punycode_js = require_punycode();
      punycode_js = __toESM(punycode_js, 1);
      var utils_exports = /* @__PURE__ */ __exportAll({
        arrayReplaceAt: () => arrayReplaceAt,
        asciiTrim: () => asciiTrim,
        assign: () => assign,
        escapeHtml: () => escapeHtml,
        escapeRE: () => escapeRE,
        fromCodePoint: () => fromCodePoint,
        has: () => has,
        isMdAsciiPunct: () => isMdAsciiPunct,
        isPunctChar: () => isPunctChar,
        isPunctCharCode: () => isPunctCharCode,
        isSpace: () => isSpace,
        isString: () => isString,
        isValidEntityCode: () => isValidEntityCode,
        isWhiteSpace: () => isWhiteSpace,
        lib: () => lib,
        normalizeReference: () => normalizeReference,
        unescapeAll: () => unescapeAll,
        unescapeMd: () => unescapeMd
      });
      function _class(obj) {
        return Object.prototype.toString.call(obj);
      }
      function isString(obj) {
        return _class(obj) === "[object String]";
      }
      var _hasOwnProperty = Object.prototype.hasOwnProperty;
      function has(object, key) {
        return _hasOwnProperty.call(object, key);
      }
      function assign(obj) {
        Array.prototype.slice.call(arguments, 1).forEach(function(source) {
          if (!source) return;
          if (typeof source !== "object") throw new TypeError(source + "must be object");
          Object.keys(source).forEach(function(key) {
            obj[key] = source[key];
          });
        });
        return obj;
      }
      function arrayReplaceAt(src, pos, newElements) {
        return [].concat(src.slice(0, pos), newElements, src.slice(pos + 1));
      }
      function isValidEntityCode(c) {
        if (c >= 55296 && c <= 57343) return false;
        if (c >= 64976 && c <= 65007) return false;
        if ((c & 65535) === 65535 || (c & 65535) === 65534) return false;
        if (c >= 0 && c <= 8) return false;
        if (c === 11) return false;
        if (c >= 14 && c <= 31) return false;
        if (c >= 127 && c <= 159) return false;
        if (c > 1114111) return false;
        return true;
      }
      function fromCodePoint(c) {
        if (c > 65535) {
          c -= 65536;
          const surrogate1 = 55296 + (c >> 10);
          const surrogate2 = 56320 + (c & 1023);
          return String.fromCharCode(surrogate1, surrogate2);
        }
        return String.fromCharCode(c);
      }
      var UNESCAPE_MD_RE = /\\([!"#$%&'()*+,\-./:;<=>?@[\\\]^_`{|}~])/g;
      var UNESCAPE_ALL_RE = new RegExp(UNESCAPE_MD_RE.source + "|" + /&([a-z#][a-z0-9]{1,31});/gi.source, "gi");
      var DIGITAL_ENTITY_TEST_RE = /^#((?:x[a-f0-9]{1,8}|[0-9]{1,8}))$/i;
      function replaceEntityPattern(match, name) {
        if (name.charCodeAt(0) === 35 && DIGITAL_ENTITY_TEST_RE.test(name)) {
          const code2 = name[1].toLowerCase() === "x" ? parseInt(name.slice(2), 16) : parseInt(name.slice(1), 10);
          if (isValidEntityCode(code2)) return fromCodePoint(code2);
          return match;
        }
        const decoded = (0, entities.decodeHTML)(match);
        if (decoded !== match) return decoded;
        return match;
      }
      function unescapeMd(str) {
        if (str.indexOf("\\") < 0) return str;
        return str.replace(UNESCAPE_MD_RE, "$1");
      }
      function unescapeAll(str) {
        if (str.indexOf("\\") < 0 && str.indexOf("&") < 0) return str;
        return str.replace(UNESCAPE_ALL_RE, function(match, escaped, entity2) {
          if (escaped) return escaped;
          return replaceEntityPattern(match, entity2);
        });
      }
      var HTML_ESCAPE_TEST_RE = /[&<>"]/;
      var HTML_ESCAPE_REPLACE_RE = /[&<>"]/g;
      var HTML_REPLACEMENTS = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;"
      };
      function replaceUnsafeChar(ch) {
        return HTML_REPLACEMENTS[ch];
      }
      function escapeHtml(str) {
        if (HTML_ESCAPE_TEST_RE.test(str)) return str.replace(HTML_ESCAPE_REPLACE_RE, replaceUnsafeChar);
        return str;
      }
      var REGEXP_ESCAPE_RE = /[.?*+^$[\]\\(){}|-]/g;
      function escapeRE(str) {
        return str.replace(REGEXP_ESCAPE_RE, "\\$&");
      }
      function isSpace(code2) {
        switch (code2) {
          case 9:
          case 32:
            return true;
        }
        return false;
      }
      function isWhiteSpace(code2) {
        if (code2 >= 8192 && code2 <= 8202) return true;
        switch (code2) {
          case 9:
          case 10:
          case 11:
          case 12:
          case 13:
          case 32:
          case 160:
          case 5760:
          case 8239:
          case 8287:
          case 12288:
            return true;
        }
        return false;
      }
      function isPunctChar(ch) {
        return uc_micro.P.test(ch) || uc_micro.S.test(ch);
      }
      function isPunctCharCode(code2) {
        return isPunctChar(fromCodePoint(code2));
      }
      function isMdAsciiPunct(ch) {
        switch (ch) {
          case 33:
          case 34:
          case 35:
          case 36:
          case 37:
          case 38:
          case 39:
          case 40:
          case 41:
          case 42:
          case 43:
          case 44:
          case 45:
          case 46:
          case 47:
          case 58:
          case 59:
          case 60:
          case 61:
          case 62:
          case 63:
          case 64:
          case 91:
          case 92:
          case 93:
          case 94:
          case 95:
          case 96:
          case 123:
          case 124:
          case 125:
          case 126:
            return true;
          default:
            return false;
        }
      }
      function normalizeReference(str) {
        str = str.trim().replace(/\s+/g, " ");
        if ("\u1E9E".toLowerCase() === "\u1E7E")
          str = str.replace(/ẞ/g, "\xDF");
        return str.toLowerCase().toUpperCase();
      }
      function isAsciiTrimmable(c) {
        return c === 32 || c === 9 || c === 10 || c === 13;
      }
      function asciiTrim(str) {
        let start = 0;
        for (; start < str.length; start++) if (!isAsciiTrimmable(str.charCodeAt(start))) break;
        let end = str.length - 1;
        for (; end >= start; end--) if (!isAsciiTrimmable(str.charCodeAt(end))) break;
        return str.slice(start, end + 1);
      }
      var lib = {
        mdurl,
        ucmicro: uc_micro
      };
      function parseLinkLabel(state, start, disableNested) {
        var _state$linkLabelEnds, _state$imageLabelEnds;
        const cache = disableNested ? (_state$linkLabelEnds = state.linkLabelEnds) !== null && _state$linkLabelEnds !== void 0 ? _state$linkLabelEnds : state.linkLabelEnds = {} : (_state$imageLabelEnds = state.imageLabelEnds) !== null && _state$imageLabelEnds !== void 0 ? _state$imageLabelEnds : state.imageLabelEnds = {};
        const max = state.posMax;
        const cached = cache[start];
        if (cached !== void 0) return cached < max ? cached : -1;
        const oldPos = state.pos;
        let labelEnd = -1;
        let level = 1;
        state.pos = start + 1;
        while (state.pos < max) {
          var _cache$prevPos, _state$linkLabelEnds2;
          const marker = state.src.charCodeAt(state.pos);
          if (marker === 93) {
            level--;
            if (level === 0) {
              labelEnd = state.pos;
              break;
            }
          }
          const prevPos = state.pos;
          state.md.inline.skipToken(state);
          if (marker !== 91) continue;
          if (state.pos !== prevPos + 1) {
            if (disableNested) break;
            continue;
          }
          if (cache[prevPos] === -1) break;
          const end = (_cache$prevPos = cache[prevPos]) !== null && _cache$prevPos !== void 0 ? _cache$prevPos : (_state$linkLabelEnds2 = state.linkLabelEnds) === null || _state$linkLabelEnds2 === void 0 ? void 0 : _state$linkLabelEnds2[prevPos];
          if (end !== void 0 && end >= 0) state.pos = end;
          level++;
        }
        state.pos = oldPos;
        if (labelEnd >= 0 || max === state.src.length) cache[start] = labelEnd;
        return labelEnd;
      }
      function parseLinkDestination(str, start, max) {
        let code2;
        let pos = start;
        const result = {
          ok: false,
          pos: 0,
          str: ""
        };
        if (str.charCodeAt(pos) === 60) {
          pos++;
          while (pos < max) {
            code2 = str.charCodeAt(pos);
            if (code2 === 10) return result;
            if (code2 === 60) return result;
            if (code2 === 62) {
              result.pos = pos + 1;
              result.str = unescapeAll(str.slice(start + 1, pos));
              result.ok = true;
              return result;
            }
            if (code2 === 92 && pos + 1 < max) {
              pos += 2;
              continue;
            }
            pos++;
          }
          return result;
        }
        let level = 0;
        while (pos < max) {
          code2 = str.charCodeAt(pos);
          if (code2 === 32) break;
          if (code2 < 32 || code2 === 127) break;
          if (code2 === 92 && pos + 1 < max) {
            if (str.charCodeAt(pos + 1) === 32) {
              pos++;
              continue;
            }
            pos += 2;
            continue;
          }
          if (code2 === 40) {
            level++;
            if (level > 32) return result;
          }
          if (code2 === 41) {
            if (level === 0) break;
            level--;
          }
          pos++;
        }
        if (start === pos) return result;
        if (level !== 0) return result;
        result.str = unescapeAll(str.slice(start, pos));
        result.pos = pos;
        result.ok = true;
        return result;
      }
      function parseLinkTitle(str, start, max, prev_state) {
        let code2;
        let pos = start;
        const state = {
          ok: false,
          can_continue: false,
          pos: 0,
          str: "",
          marker: 0
        };
        if (prev_state) {
          state.str = prev_state.str;
          state.marker = prev_state.marker;
        } else {
          if (pos >= max) return state;
          let marker = str.charCodeAt(pos);
          if (marker !== 34 && marker !== 39 && marker !== 40) return state;
          start++;
          pos++;
          if (marker === 40) marker = 41;
          state.marker = marker;
        }
        while (pos < max) {
          code2 = str.charCodeAt(pos);
          if (code2 === state.marker) {
            state.pos = pos + 1;
            state.str += unescapeAll(str.slice(start, pos));
            state.ok = true;
            return state;
          } else if (code2 === 40 && state.marker === 41) return state;
          else if (code2 === 92 && pos + 1 < max) pos++;
          pos++;
        }
        state.can_continue = true;
        state.str += unescapeAll(str.slice(start, pos));
        return state;
      }
      var helpers_exports = /* @__PURE__ */ __exportAll({
        parseLinkDestination: () => parseLinkDestination,
        parseLinkLabel: () => parseLinkLabel,
        parseLinkTitle: () => parseLinkTitle
      });
      var default_rules = {};
      default_rules.code_inline = function(tokens, idx, options, env, slf) {
        const token = tokens[idx];
        return "<code" + slf.renderAttrs(token) + ">" + escapeHtml(token.content) + "</code>";
      };
      default_rules.code_block = function(tokens, idx, options, env, slf) {
        const token = tokens[idx];
        return "<pre" + slf.renderAttrs(token) + "><code>" + escapeHtml(tokens[idx].content) + "</code></pre>\n";
      };
      default_rules.fence = function(tokens, idx, options, env, slf) {
        const token = tokens[idx];
        const info = token.info ? unescapeAll(token.info).trim() : "";
        let langName = "";
        let langAttrs = "";
        if (info) {
          const arr = info.split(/(\s+)/g);
          langName = arr[0];
          langAttrs = arr.slice(2).join("");
        }
        let highlighted;
        if (options.highlight) highlighted = options.highlight(token.content, langName, langAttrs) || escapeHtml(token.content);
        else highlighted = escapeHtml(token.content);
        if (highlighted.indexOf("<pre") === 0) return highlighted + "\n";
        if (info) {
          const i = token.attrIndex("class");
          const tmpAttrs = token.attrs ? token.attrs.slice() : [];
          if (i < 0) tmpAttrs.push(["class", options.langPrefix + langName]);
          else {
            tmpAttrs[i] = tmpAttrs[i].slice();
            tmpAttrs[i][1] += " " + options.langPrefix + langName;
          }
          const tmpToken = { attrs: tmpAttrs };
          return `<pre><code${slf.renderAttrs(tmpToken)}>${highlighted}</code></pre>
`;
        }
        return `<pre><code${slf.renderAttrs(token)}>${highlighted}</code></pre>
`;
      };
      default_rules.image = function(tokens, idx, options, env, slf) {
        const token = tokens[idx];
        token.attrs[token.attrIndex("alt")][1] = slf.renderInlineAsText(token.children, options, env);
        return slf.renderToken(tokens, idx, options);
      };
      default_rules.hardbreak = function(tokens, idx, options) {
        return options.xhtmlOut ? "<br />\n" : "<br>\n";
      };
      default_rules.softbreak = function(tokens, idx, options) {
        return options.breaks ? options.xhtmlOut ? "<br />\n" : "<br>\n" : "\n";
      };
      default_rules.text = function(tokens, idx) {
        return escapeHtml(tokens[idx].content);
      };
      default_rules.html_block = function(tokens, idx) {
        return tokens[idx].content;
      };
      default_rules.html_inline = function(tokens, idx) {
        return tokens[idx].content;
      };
      function Renderer() {
        this.rules = assign({}, default_rules);
      }
      Renderer.prototype.renderAttrs = function renderAttrs(token) {
        let i, l, result;
        if (!token.attrs) return "";
        result = "";
        for (i = 0, l = token.attrs.length; i < l; i++) result += " " + escapeHtml(token.attrs[i][0]) + '="' + escapeHtml(token.attrs[i][1]) + '"';
        return result;
      };
      Renderer.prototype.renderToken = function renderToken(tokens, idx, options) {
        const token = tokens[idx];
        let result = "";
        if (token.hidden) return "";
        if (token.block && token.nesting !== -1 && idx && tokens[idx - 1].hidden) result += "\n";
        result += (token.nesting === -1 ? "</" : "<") + token.tag;
        result += this.renderAttrs(token);
        if (token.nesting === 0 && options.xhtmlOut) result += " /";
        let needLf = false;
        if (token.block) {
          needLf = true;
          if (token.nesting === 1) {
            if (idx + 1 < tokens.length) {
              const nextToken = tokens[idx + 1];
              if (nextToken.type === "inline" || nextToken.hidden) needLf = false;
              else if (nextToken.nesting === -1 && nextToken.tag === token.tag) needLf = false;
            }
          }
        }
        result += needLf ? ">\n" : ">";
        return result;
      };
      Renderer.prototype.renderInline = function(tokens, options, env) {
        let result = "";
        const rules = this.rules;
        for (let i = 0, len = tokens.length; i < len; i++) {
          const type = tokens[i].type;
          if (typeof rules[type] !== "undefined") result += rules[type](tokens, i, options, env, this);
          else result += this.renderToken(tokens, i, options);
        }
        return result;
      };
      Renderer.prototype.renderInlineAsText = function(tokens, options, env) {
        let result = "";
        for (let i = 0, len = tokens.length; i < len; i++) switch (tokens[i].type) {
          case "text":
            result += tokens[i].content;
            break;
          case "image":
            result += this.renderInlineAsText(tokens[i].children, options, env);
            break;
          case "html_inline":
          case "html_block":
            result += tokens[i].content;
            break;
          case "softbreak":
          case "hardbreak":
            result += "\n";
            break;
          default:
        }
        return result;
      };
      Renderer.prototype.render = function(tokens, options, env) {
        let result = "";
        const rules = this.rules;
        for (let i = 0, len = tokens.length; i < len; i++) {
          const type = tokens[i].type;
          if (type === "inline") result += this.renderInline(tokens[i].children, options, env);
          else if (typeof rules[type] !== "undefined") result += rules[type](tokens, i, options, env, this);
          else result += this.renderToken(tokens, i, options, env);
        }
        return result;
      };
      function Ruler() {
        this.__rules__ = [];
        this.__cache__ = null;
      }
      Ruler.prototype.__find__ = function(name) {
        for (let i = 0; i < this.__rules__.length; i++) if (this.__rules__[i].name === name) return i;
        return -1;
      };
      Ruler.prototype.__compile__ = function() {
        const self2 = this;
        const chains = [""];
        self2.__rules__.forEach(function(rule) {
          if (!rule.enabled) return;
          rule.alt.forEach(function(altName) {
            if (chains.indexOf(altName) < 0) chains.push(altName);
          });
        });
        self2.__cache__ = {};
        chains.forEach(function(chain) {
          self2.__cache__[chain] = [];
          self2.__rules__.forEach(function(rule) {
            if (!rule.enabled) return;
            if (chain && rule.alt.indexOf(chain) < 0) return;
            self2.__cache__[chain].push(rule.fn);
          });
        });
      };
      Ruler.prototype.at = function(name, fn, options) {
        const index = this.__find__(name);
        const opt = options || {};
        if (index === -1) throw new Error("Parser rule not found: " + name);
        this.__rules__[index].fn = fn;
        this.__rules__[index].alt = opt.alt || [];
        this.__cache__ = null;
      };
      Ruler.prototype.before = function(beforeName, ruleName, fn, options) {
        const index = this.__find__(beforeName);
        const opt = options || {};
        if (index === -1) throw new Error("Parser rule not found: " + beforeName);
        this.__rules__.splice(index, 0, {
          name: ruleName,
          enabled: true,
          fn,
          alt: opt.alt || []
        });
        this.__cache__ = null;
      };
      Ruler.prototype.after = function(afterName, ruleName, fn, options) {
        const index = this.__find__(afterName);
        const opt = options || {};
        if (index === -1) throw new Error("Parser rule not found: " + afterName);
        this.__rules__.splice(index + 1, 0, {
          name: ruleName,
          enabled: true,
          fn,
          alt: opt.alt || []
        });
        this.__cache__ = null;
      };
      Ruler.prototype.push = function(ruleName, fn, options) {
        const opt = options || {};
        this.__rules__.push({
          name: ruleName,
          enabled: true,
          fn,
          alt: opt.alt || []
        });
        this.__cache__ = null;
      };
      Ruler.prototype.enable = function(list2, ignoreInvalid) {
        if (!Array.isArray(list2)) list2 = [list2];
        const result = [];
        list2.forEach(function(name) {
          const idx = this.__find__(name);
          if (idx < 0) {
            if (ignoreInvalid) return;
            throw new Error("Rules manager: invalid rule name " + name);
          }
          this.__rules__[idx].enabled = true;
          result.push(name);
        }, this);
        this.__cache__ = null;
        return result;
      };
      Ruler.prototype.enableOnly = function(list2, ignoreInvalid) {
        if (!Array.isArray(list2)) list2 = [list2];
        this.__rules__.forEach(function(rule) {
          rule.enabled = false;
        });
        this.enable(list2, ignoreInvalid);
      };
      Ruler.prototype.disable = function(list2, ignoreInvalid) {
        if (!Array.isArray(list2)) list2 = [list2];
        const result = [];
        list2.forEach(function(name) {
          const idx = this.__find__(name);
          if (idx < 0) {
            if (ignoreInvalid) return;
            throw new Error("Rules manager: invalid rule name " + name);
          }
          this.__rules__[idx].enabled = false;
          result.push(name);
        }, this);
        this.__cache__ = null;
        return result;
      };
      Ruler.prototype.getRules = function(chainName) {
        if (this.__cache__ === null) this.__compile__();
        return this.__cache__[chainName] || [];
      };
      function Token(type, tag, nesting) {
        this.type = type;
        this.tag = tag;
        this.attrs = null;
        this.map = null;
        this.nesting = nesting;
        this.level = 0;
        this.children = null;
        this.content = "";
        this.markup = "";
        this.info = "";
        this.meta = null;
        this.block = false;
        this.hidden = false;
      }
      Token.prototype.attrIndex = function attrIndex(name) {
        if (!this.attrs) return -1;
        const attrs = this.attrs;
        for (let i = 0, len = attrs.length; i < len; i++) if (attrs[i][0] === name) return i;
        return -1;
      };
      Token.prototype.attrPush = function attrPush(attrData) {
        if (this.attrs) this.attrs.push(attrData);
        else this.attrs = [attrData];
      };
      Token.prototype.attrSet = function attrSet(name, value) {
        const idx = this.attrIndex(name);
        const attrData = [name, value];
        if (idx < 0) this.attrPush(attrData);
        else this.attrs[idx] = attrData;
      };
      Token.prototype.attrGet = function attrGet(name) {
        const idx = this.attrIndex(name);
        let value = null;
        if (idx >= 0) value = this.attrs[idx][1];
        return value;
      };
      Token.prototype.attrJoin = function attrJoin(name, value) {
        const idx = this.attrIndex(name);
        if (idx < 0) this.attrPush([name, value]);
        else this.attrs[idx][1] = this.attrs[idx][1] + " " + value;
      };
      function StateCore(src, md, env) {
        this.src = src;
        this.env = env;
        this.tokens = [];
        this.inlineMode = false;
        this.md = md;
      }
      StateCore.prototype.Token = Token;
      var NEWLINES_RE = /\r\n?|\n/g;
      var NULL_RE = /\0/g;
      function normalize(state) {
        let str;
        str = state.src.replace(NEWLINES_RE, "\n");
        str = str.replace(NULL_RE, "\uFFFD");
        state.src = str;
      }
      function block(state) {
        let token;
        if (state.inlineMode) {
          token = new state.Token("inline", "", 0);
          token.content = state.src;
          token.map = [0, 1];
          token.children = [];
          state.tokens.push(token);
        } else state.md.block.parse(state.src, state.md, state.env, state.tokens);
      }
      function inline(state) {
        var _state$env;
        const tokens = state.tokens;
        if ((_state$env = state.env) === null || _state$env === void 0 ? void 0 : _state$env.references) state.env.referenceBudget = Math.max(1e5, state.src.length);
        for (let i = 0, l = tokens.length; i < l; i++) {
          const tok = tokens[i];
          if (tok.type === "inline") state.md.inline.parse(tok.content, state.md, state.env, tok.children);
        }
      }
      function isLinkOpen$1(str) {
        return /^<a[>\s]/i.test(str);
      }
      function isLinkClose$1(str) {
        return /^<\/a\s*>/i.test(str);
      }
      function linkify$1(state) {
        const blockTokens = state.tokens;
        if (!state.md.options.linkify) return;
        for (let j = 0, l = blockTokens.length; j < l; j++) {
          if (blockTokens[j].type !== "inline" || !state.md.linkify.pretest(blockTokens[j].content)) continue;
          const tokens = blockTokens[j].children;
          const replacements = [];
          let htmlLinkLevel = 0;
          for (let i = tokens.length - 1; i >= 0; i--) {
            const currentToken = tokens[i];
            if (currentToken.type === "link_close") {
              i--;
              while (tokens[i].level !== currentToken.level && tokens[i].type !== "link_open") i--;
              continue;
            }
            if (currentToken.type === "html_inline") {
              if (isLinkOpen$1(currentToken.content) && htmlLinkLevel > 0) htmlLinkLevel--;
              if (isLinkClose$1(currentToken.content)) htmlLinkLevel++;
            }
            if (htmlLinkLevel > 0) continue;
            if (currentToken.type === "text" && state.md.linkify.test(currentToken.content)) {
              const text2 = currentToken.content;
              let links = state.md.linkify.match(text2);
              const nodes = [];
              let level = currentToken.level;
              let lastPos = 0;
              if (links.length > 0 && links[0].index === 0 && i > 0 && tokens[i - 1].type === "text_special") links = links.slice(1);
              for (let ln = 0; ln < links.length; ln++) {
                const url = links[ln].url;
                const fullUrl = state.md.normalizeLink(url);
                if (!state.md.validateLink(fullUrl)) continue;
                let urlText = links[ln].text;
                if (!links[ln].schema) urlText = state.md.normalizeLinkText("http://" + urlText).replace(/^http:\/\//, "");
                else if (links[ln].schema === "mailto:" && !/^mailto:/i.test(urlText)) urlText = state.md.normalizeLinkText("mailto:" + urlText).replace(/^mailto:/, "");
                else urlText = state.md.normalizeLinkText(urlText);
                const pos = links[ln].index;
                if (pos > lastPos) {
                  const token = new state.Token("text", "", 0);
                  token.content = text2.slice(lastPos, pos);
                  token.level = level;
                  nodes.push(token);
                }
                const token_o = new state.Token("link_open", "a", 1);
                token_o.attrs = [["href", fullUrl]];
                token_o.level = level++;
                token_o.markup = "linkify";
                token_o.info = "auto";
                nodes.push(token_o);
                const token_t = new state.Token("text", "", 0);
                token_t.content = urlText;
                token_t.level = level;
                nodes.push(token_t);
                const token_c = new state.Token("link_close", "a", -1);
                token_c.level = --level;
                token_c.markup = "linkify";
                token_c.info = "auto";
                nodes.push(token_c);
                lastPos = links[ln].lastIndex;
              }
              if (lastPos < text2.length) {
                const token = new state.Token("text", "", 0);
                token.content = text2.slice(lastPos);
                token.level = level;
                nodes.push(token);
              }
              replacements.push({
                index: i,
                nodes
              });
            }
          }
          if (replacements.length > 0) {
            let newTokensLength = tokens.length;
            for (const replacement of replacements) newTokensLength += replacement.nodes.length - 1;
            const newTokens = new Array(newTokensLength);
            let replacementIndex = 0;
            let newTokenIndex = 0;
            replacements.reverse();
            for (let i = 0; i < tokens.length; i++) {
              const replacement = replacements[replacementIndex];
              if ((replacement === null || replacement === void 0 ? void 0 : replacement.index) === i) {
                for (const node of replacement.nodes) newTokens[newTokenIndex++] = node;
                replacementIndex++;
              } else newTokens[newTokenIndex++] = tokens[i];
            }
            blockTokens[j].children = newTokens;
          }
        }
      }
      var RARE_RE = /\+-|\.\.|\?\?\?\?|!!!!|,,|--/;
      var SCOPED_ABBR_TEST_RE = /\((c|tm|r)\)/i;
      var SCOPED_ABBR_RE = /\((c|tm|r)\)/gi;
      var SCOPED_ABBR = {
        c: "\xA9",
        r: "\xAE",
        tm: "\u2122"
      };
      function replaceFn(match, name) {
        return SCOPED_ABBR[name.toLowerCase()];
      }
      function replace_scoped(inlineTokens) {
        let inside_autolink = 0;
        for (let i = inlineTokens.length - 1; i >= 0; i--) {
          const token = inlineTokens[i];
          if (token.type === "text" && !inside_autolink) token.content = token.content.replace(SCOPED_ABBR_RE, replaceFn);
          if (token.type === "link_open" && token.info === "auto") inside_autolink--;
          if (token.type === "link_close" && token.info === "auto") inside_autolink++;
        }
      }
      function replace_rare(inlineTokens) {
        let inside_autolink = 0;
        for (let i = inlineTokens.length - 1; i >= 0; i--) {
          const token = inlineTokens[i];
          if (token.type === "text" && !inside_autolink) {
            if (RARE_RE.test(token.content)) token.content = token.content.replace(/\+-/g, "\xB1").replace(/\.{2,}/g, "\u2026").replace(/([?!])…/g, "$1..").replace(/([?!]){4,}/g, "$1$1$1").replace(/,{2,}/g, ",").replace(/(^|[^-])---(?=[^-]|$)/gm, "$1\u2014").replace(/(^|\s)--(?=\s|$)/gm, "$1\u2013").replace(/(^|[^-\s])--(?=[^-\s]|$)/gm, "$1\u2013");
          }
          if (token.type === "link_open" && token.info === "auto") inside_autolink--;
          if (token.type === "link_close" && token.info === "auto") inside_autolink++;
        }
      }
      function replace(state) {
        let blkIdx;
        if (!state.md.options.typographer) return;
        for (blkIdx = state.tokens.length - 1; blkIdx >= 0; blkIdx--) {
          if (state.tokens[blkIdx].type !== "inline") continue;
          if (SCOPED_ABBR_TEST_RE.test(state.tokens[blkIdx].content)) replace_scoped(state.tokens[blkIdx].children);
          if (RARE_RE.test(state.tokens[blkIdx].content)) replace_rare(state.tokens[blkIdx].children);
        }
      }
      var QUOTE_TEST_RE = /['"]/;
      var QUOTE_RE = /['"]/g;
      var APOSTROPHE = "\u2019";
      var MAX_OPENERS = 1e3;
      function truncateStack(stack, heads, length) {
        while (stack.length > length) {
          const item = stack.pop();
          if (item.isSingleQuote) heads.single = item.prevSameQuoteIdx;
          else heads.double = item.prevSameQuoteIdx;
        }
      }
      function addReplacement(replacements, tokenIdx, pos, ch) {
        if (!replacements[tokenIdx]) replacements[tokenIdx] = [];
        replacements[tokenIdx].push({
          pos,
          ch
        });
      }
      function applyReplacements(str, replacements) {
        let result = "";
        let lastPos = 0;
        replacements.sort((a, b) => a.pos - b.pos);
        for (let i = 0; i < replacements.length; i++) {
          const replacement = replacements[i];
          result += str.slice(lastPos, replacement.pos) + replacement.ch;
          lastPos = replacement.pos + 1;
        }
        return result + str.slice(lastPos);
      }
      function process_inlines(tokens, state) {
        let j;
        const stack = [];
        const heads = {
          single: -1,
          double: -1
        };
        const replacements = {};
        for (let i = 0; i < tokens.length; i++) {
          const token = tokens[i];
          const thisLevel = tokens[i].level;
          for (j = stack.length - 1; j >= 0; j--) if (stack[j].level <= thisLevel) break;
          truncateStack(stack, heads, j + 1);
          if (token.type !== "text") continue;
          const text2 = token.content;
          let pos = 0;
          const max = text2.length;
          OUTER: while (pos < max) {
            QUOTE_RE.lastIndex = pos;
            const t = QUOTE_RE.exec(text2);
            if (!t) break;
            let canOpen = true;
            let canClose = true;
            pos = t.index + 1;
            const isSingle = t[0] === "'";
            let lastChar = 32;
            if (t.index - 1 >= 0) lastChar = text2.charCodeAt(t.index - 1);
            else for (j = i - 1; j >= 0; j--) {
              if (tokens[j].type === "softbreak" || tokens[j].type === "hardbreak") break;
              if (!tokens[j].content) continue;
              lastChar = tokens[j].content.charCodeAt(tokens[j].content.length - 1);
              break;
            }
            let nextChar = 32;
            if (pos < max) nextChar = text2.charCodeAt(pos);
            else for (j = i + 1; j < tokens.length; j++) {
              if (tokens[j].type === "softbreak" || tokens[j].type === "hardbreak") break;
              if (!tokens[j].content) continue;
              nextChar = tokens[j].content.charCodeAt(0);
              break;
            }
            const isLastPunctChar = isMdAsciiPunct(lastChar) || isPunctCharCode(lastChar);
            const isNextPunctChar = isMdAsciiPunct(nextChar) || isPunctCharCode(nextChar);
            const isLastWhiteSpace = isWhiteSpace(lastChar);
            const isNextWhiteSpace = isWhiteSpace(nextChar);
            if (isNextWhiteSpace) canOpen = false;
            else if (isNextPunctChar) {
              if (!(isLastWhiteSpace || isLastPunctChar)) canOpen = false;
            }
            if (isLastWhiteSpace) canClose = false;
            else if (isLastPunctChar) {
              if (!(isNextWhiteSpace || isNextPunctChar)) canClose = false;
            }
            if (nextChar === 34 && t[0] === '"') {
              if (lastChar >= 48 && lastChar <= 57) canClose = canOpen = false;
            }
            if (canOpen && canClose) {
              canOpen = isLastPunctChar;
              canClose = isNextPunctChar;
            }
            if (!canOpen && !canClose) {
              if (isSingle) addReplacement(replacements, i, t.index, APOSTROPHE);
              continue;
            }
            if (canClose) {
              j = isSingle ? heads.single : heads.double;
              if (j >= 0 && stack[j].level === thisLevel) {
                const item = stack[j];
                let openQuote;
                let closeQuote;
                if (isSingle) {
                  openQuote = state.md.options.quotes[2];
                  closeQuote = state.md.options.quotes[3];
                } else {
                  openQuote = state.md.options.quotes[0];
                  closeQuote = state.md.options.quotes[1];
                }
                addReplacement(replacements, i, t.index, closeQuote);
                addReplacement(replacements, item.tokenIdx, item.contentPos, openQuote);
                truncateStack(stack, heads, j);
                continue OUTER;
              }
            }
            if (canOpen) {
              if (stack.length >= MAX_OPENERS) return;
              stack.push({
                tokenIdx: i,
                contentPos: t.index,
                isSingleQuote: isSingle,
                level: thisLevel,
                prevSameQuoteIdx: isSingle ? heads.single : heads.double
              });
              if (isSingle) heads.single = stack.length - 1;
              else heads.double = stack.length - 1;
            } else if (canClose && isSingle) addReplacement(replacements, i, t.index, APOSTROPHE);
          }
        }
        Object.keys(replacements).forEach(function(tokenIdx) {
          tokens[tokenIdx].content = applyReplacements(tokens[tokenIdx].content, replacements[tokenIdx]);
        });
      }
      function smartquotes(state) {
        if (!state.md.options.typographer) return;
        for (let blkIdx = state.tokens.length - 1; blkIdx >= 0; blkIdx--) {
          if (state.tokens[blkIdx].type !== "inline" || !QUOTE_TEST_RE.test(state.tokens[blkIdx].content)) continue;
          process_inlines(state.tokens[blkIdx].children, state);
        }
      }
      function text_join(state) {
        let curr, last;
        const blockTokens = state.tokens;
        const l = blockTokens.length;
        for (let j = 0; j < l; j++) {
          if (blockTokens[j].type !== "inline") continue;
          const tokens = blockTokens[j].children;
          const max = tokens.length;
          for (curr = 0; curr < max; curr++) if (tokens[curr].type === "text_special") tokens[curr].type = "text";
          for (curr = last = 0; curr < max; curr++) if (tokens[curr].type === "text" && curr + 1 < max && tokens[curr + 1].type === "text") tokens[curr + 1].content = tokens[curr].content + tokens[curr + 1].content;
          else {
            if (curr !== last) tokens[last] = tokens[curr];
            last++;
          }
          if (curr !== last) tokens.length = last;
        }
      }
      var _rules$2 = [
        ["normalize", normalize],
        ["block", block],
        ["inline", inline],
        ["linkify", linkify$1],
        ["replacements", replace],
        ["smartquotes", smartquotes],
        ["text_join", text_join]
      ];
      function Core() {
        this.ruler = new Ruler();
        for (let i = 0; i < _rules$2.length; i++) this.ruler.push(_rules$2[i][0], _rules$2[i][1]);
      }
      Core.prototype.process = function(state) {
        const rules = this.ruler.getRules("");
        for (let i = 0, l = rules.length; i < l; i++) rules[i](state);
      };
      Core.prototype.State = StateCore;
      function StateBlock(src, md, env, tokens) {
        this.src = src;
        this.md = md;
        this.env = env;
        this.tokens = tokens;
        this.bMarks = [];
        this.eMarks = [];
        this.tShift = [];
        this.sCount = [];
        this.bsCount = [];
        this.blkIndent = 0;
        this.line = 0;
        this.lineMax = 0;
        this.tight = false;
        this.ddIndent = -1;
        this.listIndent = -1;
        this.parentType = "root";
        this.level = 0;
        const s = this.src;
        for (let start = 0, pos = 0, indent = 0, offset = 0, len = s.length, indent_found = false; pos < len; pos++) {
          const ch = s.charCodeAt(pos);
          if (!indent_found) if (isSpace(ch)) {
            indent++;
            if (ch === 9) offset += 4 - offset % 4;
            else offset++;
            continue;
          } else indent_found = true;
          if (ch === 10 || pos === len - 1) {
            if (ch !== 10) pos++;
            this.bMarks.push(start);
            this.eMarks.push(pos);
            this.tShift.push(indent);
            this.sCount.push(offset);
            this.bsCount.push(0);
            indent_found = false;
            indent = 0;
            offset = 0;
            start = pos + 1;
          }
        }
        this.bMarks.push(s.length);
        this.eMarks.push(s.length);
        this.tShift.push(0);
        this.sCount.push(0);
        this.bsCount.push(0);
        this.lineMax = this.bMarks.length - 1;
      }
      StateBlock.prototype.push = function(type, tag, nesting) {
        const token = new Token(type, tag, nesting);
        token.block = true;
        if (nesting < 0) this.level--;
        token.level = this.level;
        if (nesting > 0) this.level++;
        this.tokens.push(token);
        return token;
      };
      StateBlock.prototype.isEmpty = function isEmpty(line) {
        return this.bMarks[line] + this.tShift[line] >= this.eMarks[line];
      };
      StateBlock.prototype.skipEmptyLines = function skipEmptyLines(from) {
        for (let max = this.lineMax; from < max; from++) if (this.bMarks[from] + this.tShift[from] < this.eMarks[from]) break;
        return from;
      };
      StateBlock.prototype.skipSpaces = function skipSpaces(pos) {
        for (let max = this.src.length; pos < max; pos++) if (!isSpace(this.src.charCodeAt(pos))) break;
        return pos;
      };
      StateBlock.prototype.skipSpacesBack = function skipSpacesBack(pos, min) {
        if (pos <= min) return pos;
        while (pos > min) if (!isSpace(this.src.charCodeAt(--pos))) return pos + 1;
        return pos;
      };
      StateBlock.prototype.skipChars = function skipChars(pos, code2) {
        for (let max = this.src.length; pos < max; pos++) if (this.src.charCodeAt(pos) !== code2) break;
        return pos;
      };
      StateBlock.prototype.skipCharsBack = function skipCharsBack(pos, code2, min) {
        if (pos <= min) return pos;
        while (pos > min) if (code2 !== this.src.charCodeAt(--pos)) return pos + 1;
        return pos;
      };
      StateBlock.prototype.getLines = function getLines(begin, end, indent, keepLastLF) {
        if (begin >= end) return "";
        const queue = new Array(end - begin);
        for (let i = 0, line = begin; line < end; line++, i++) {
          let lineIndent = 0;
          const lineStart = this.bMarks[line];
          let first = lineStart;
          let last;
          if (line + 1 < end || keepLastLF) last = this.eMarks[line] + 1;
          else last = this.eMarks[line];
          while (first < last && lineIndent < indent) {
            const ch = this.src.charCodeAt(first);
            if (isSpace(ch)) if (ch === 9) lineIndent += 4 - (lineIndent + this.bsCount[line]) % 4;
            else lineIndent++;
            else if (first - lineStart < this.tShift[line]) lineIndent++;
            else break;
            first++;
          }
          if (lineIndent > indent) queue[i] = new Array(lineIndent - indent + 1).join(" ") + this.src.slice(first, last);
          else queue[i] = this.src.slice(first, last);
        }
        return queue.join("");
      };
      StateBlock.prototype.Token = Token;
      function getLine(state, line) {
        const pos = state.bMarks[line] + state.tShift[line];
        const max = state.eMarks[line];
        return state.src.slice(pos, max);
      }
      function escapedSplit(str) {
        const result = [];
        const max = str.length;
        let pos = 0;
        let ch = str.charCodeAt(pos);
        let isEscaped = false;
        let lastPos = 0;
        let current = "";
        while (pos < max) {
          if (ch === 124) if (!isEscaped) {
            result.push(current + str.substring(lastPos, pos));
            current = "";
            lastPos = pos + 1;
          } else {
            current += str.substring(lastPos, pos - 1);
            lastPos = pos;
          }
          isEscaped = ch === 92;
          pos++;
          ch = str.charCodeAt(pos);
        }
        result.push(current + str.substring(lastPos));
        return result;
      }
      function table(state, startLine, endLine, silent) {
        var _state$env$tableCellB;
        if (startLine + 2 > endLine) return false;
        let nextLine = startLine + 1;
        if (state.sCount[nextLine] < state.blkIndent) return false;
        if (state.sCount[nextLine] - state.blkIndent >= 4) return false;
        let pos = state.bMarks[nextLine] + state.tShift[nextLine];
        if (pos >= state.eMarks[nextLine]) return false;
        const firstCh = state.src.charCodeAt(pos++);
        if (firstCh !== 124 && firstCh !== 45 && firstCh !== 58) return false;
        if (pos >= state.eMarks[nextLine]) return false;
        const secondCh = state.src.charCodeAt(pos++);
        if (secondCh !== 124 && secondCh !== 45 && secondCh !== 58 && !isSpace(secondCh)) return false;
        if (firstCh === 45 && isSpace(secondCh)) return false;
        while (pos < state.eMarks[nextLine]) {
          const ch = state.src.charCodeAt(pos);
          if (ch !== 124 && ch !== 45 && ch !== 58 && !isSpace(ch)) return false;
          pos++;
        }
        let lineText = getLine(state, startLine + 1);
        let columns = lineText.split("|");
        const aligns = [];
        for (let i = 0; i < columns.length; i++) {
          const t = columns[i].trim();
          if (!t) if (i === 0 || i === columns.length - 1) continue;
          else return false;
          if (!/^:?-+:?$/.test(t)) return false;
          if (t.charCodeAt(t.length - 1) === 58) aligns.push(t.charCodeAt(0) === 58 ? "center" : "right");
          else if (t.charCodeAt(0) === 58) aligns.push("left");
          else aligns.push("");
        }
        lineText = getLine(state, startLine).trim();
        if (lineText.indexOf("|") === -1) return false;
        if (state.sCount[startLine] - state.blkIndent >= 4) return false;
        columns = escapedSplit(lineText);
        if (columns.length && columns[0] === "") columns.shift();
        if (columns.length && columns[columns.length - 1] === "") columns.pop();
        const columnCount = columns.length;
        if (columnCount === 0 || columnCount !== aligns.length) return false;
        if (silent) return true;
        if (!state.env) state.env = {};
        state.env.tableCellBudget = (_state$env$tableCellB = state.env.tableCellBudget) !== null && _state$env$tableCellB !== void 0 ? _state$env$tableCellB : 1e5;
        const oldParentType = state.parentType;
        state.parentType = "table";
        const terminatorRules = state.md.block.ruler.getRules("blockquote");
        const token_to = state.push("table_open", "table", 1);
        const tableLines = [startLine, 0];
        token_to.map = tableLines;
        const token_tho = state.push("thead_open", "thead", 1);
        token_tho.map = [startLine, startLine + 1];
        const token_htro = state.push("tr_open", "tr", 1);
        token_htro.map = [startLine, startLine + 1];
        for (let i = 0; i < columns.length; i++) {
          const token_ho = state.push("th_open", "th", 1);
          if (aligns[i]) token_ho.attrs = [["style", "text-align:" + aligns[i]]];
          const token_il = state.push("inline", "", 0);
          token_il.content = columns[i].trim();
          token_il.children = [];
          state.push("th_close", "th", -1);
        }
        state.push("tr_close", "tr", -1);
        state.push("thead_close", "thead", -1);
        let tbodyLines;
        for (nextLine = startLine + 2; nextLine < endLine; nextLine++) {
          if (state.sCount[nextLine] < state.blkIndent) break;
          let terminate = false;
          for (let i = 0, l = terminatorRules.length; i < l; i++) if (terminatorRules[i](state, nextLine, endLine, true)) {
            terminate = true;
            break;
          }
          if (terminate) break;
          lineText = getLine(state, nextLine).trim();
          if (!lineText) break;
          if (state.sCount[nextLine] - state.blkIndent >= 4) break;
          columns = escapedSplit(lineText);
          if (columns.length && columns[0] === "") columns.shift();
          if (columns.length && columns[columns.length - 1] === "") columns.pop();
          const missingCells = Math.max(0, columnCount - columns.length);
          if (missingCells > state.env.tableCellBudget) break;
          state.env.tableCellBudget -= missingCells;
          if (nextLine === startLine + 2) {
            const token_tbo = state.push("tbody_open", "tbody", 1);
            token_tbo.map = tbodyLines = [startLine + 2, 0];
          }
          const token_tro = state.push("tr_open", "tr", 1);
          token_tro.map = [nextLine, nextLine + 1];
          for (let i = 0; i < columnCount; i++) {
            const token_tdo = state.push("td_open", "td", 1);
            if (aligns[i]) token_tdo.attrs = [["style", "text-align:" + aligns[i]]];
            const token_il = state.push("inline", "", 0);
            token_il.content = columns[i] ? columns[i].trim() : "";
            token_il.children = [];
            state.push("td_close", "td", -1);
          }
          state.push("tr_close", "tr", -1);
        }
        if (tbodyLines) {
          state.push("tbody_close", "tbody", -1);
          tbodyLines[1] = nextLine;
        }
        state.push("table_close", "table", -1);
        tableLines[1] = nextLine;
        state.parentType = oldParentType;
        state.line = nextLine;
        return true;
      }
      function code(state, startLine, endLine) {
        if (state.sCount[startLine] - state.blkIndent < 4) return false;
        let nextLine = startLine + 1;
        let last = nextLine;
        while (nextLine < endLine) {
          if (state.isEmpty(nextLine)) {
            nextLine++;
            continue;
          }
          if (state.sCount[nextLine] - state.blkIndent >= 4) {
            nextLine++;
            last = nextLine;
            continue;
          }
          break;
        }
        state.line = last;
        const token = state.push("code_block", "code", 0);
        token.content = state.getLines(startLine, last, 4 + state.blkIndent, false) + "\n";
        token.map = [startLine, state.line];
        return true;
      }
      function fence(state, startLine, endLine, silent) {
        let pos = state.bMarks[startLine] + state.tShift[startLine];
        let max = state.eMarks[startLine];
        if (state.sCount[startLine] - state.blkIndent >= 4) return false;
        if (pos + 3 > max) return false;
        const marker = state.src.charCodeAt(pos);
        if (marker !== 126 && marker !== 96) return false;
        let mem = pos;
        pos = state.skipChars(pos, marker);
        let len = pos - mem;
        if (len < 3) return false;
        const markup = state.src.slice(mem, pos);
        const params = state.src.slice(pos, max);
        if (marker === 96) {
          if (params.indexOf(String.fromCharCode(marker)) >= 0) return false;
        }
        if (silent) return true;
        let nextLine = startLine;
        let haveEndMarker = false;
        for (; ; ) {
          nextLine++;
          if (nextLine >= endLine) break;
          pos = mem = state.bMarks[nextLine] + state.tShift[nextLine];
          max = state.eMarks[nextLine];
          if (pos < max && state.sCount[nextLine] < state.blkIndent) break;
          if (state.src.charCodeAt(pos) !== marker) continue;
          if (state.sCount[nextLine] - state.blkIndent >= 4) continue;
          pos = state.skipChars(pos, marker);
          if (pos - mem < len) continue;
          pos = state.skipSpaces(pos);
          if (pos < max) continue;
          haveEndMarker = true;
          break;
        }
        len = state.sCount[startLine];
        state.line = nextLine + (haveEndMarker ? 1 : 0);
        const token = state.push("fence", "code", 0);
        token.info = params;
        token.content = state.getLines(startLine + 1, nextLine, len, true);
        token.markup = markup;
        token.map = [startLine, state.line];
        return true;
      }
      function blockquote(state, startLine, endLine, silent) {
        let pos = state.bMarks[startLine] + state.tShift[startLine];
        let max = state.eMarks[startLine];
        const oldLineMax = state.lineMax;
        if (state.sCount[startLine] - state.blkIndent >= 4) return false;
        if (state.src.charCodeAt(pos) !== 62) return false;
        if (silent) return true;
        const oldBMarks = [];
        const oldBSCount = [];
        const oldSCount = [];
        const oldTShift = [];
        const terminatorRules = state.md.block.ruler.getRules("blockquote");
        const oldParentType = state.parentType;
        state.parentType = "blockquote";
        let lastLineEmpty = false;
        let nextLine;
        for (nextLine = startLine; nextLine < endLine; nextLine++) {
          const isOutdented = state.sCount[nextLine] < state.blkIndent;
          pos = state.bMarks[nextLine] + state.tShift[nextLine];
          max = state.eMarks[nextLine];
          if (pos >= max) break;
          if (state.src.charCodeAt(pos++) === 62 && !isOutdented) {
            let initial = state.sCount[nextLine] + 1;
            let spaceAfterMarker;
            let adjustTab;
            if (state.src.charCodeAt(pos) === 32) {
              pos++;
              initial++;
              adjustTab = false;
              spaceAfterMarker = true;
            } else if (state.src.charCodeAt(pos) === 9) {
              spaceAfterMarker = true;
              if ((state.bsCount[nextLine] + initial) % 4 === 3) {
                pos++;
                initial++;
                adjustTab = false;
              } else adjustTab = true;
            } else spaceAfterMarker = false;
            let offset = initial;
            oldBMarks.push(state.bMarks[nextLine]);
            state.bMarks[nextLine] = pos;
            while (pos < max) {
              const ch = state.src.charCodeAt(pos);
              if (isSpace(ch)) if (ch === 9) offset += 4 - (offset + state.bsCount[nextLine] + (adjustTab ? 1 : 0)) % 4;
              else offset++;
              else break;
              pos++;
            }
            lastLineEmpty = pos >= max;
            oldBSCount.push(state.bsCount[nextLine]);
            state.bsCount[nextLine] = state.sCount[nextLine] + 1 + (spaceAfterMarker ? 1 : 0);
            oldSCount.push(state.sCount[nextLine]);
            state.sCount[nextLine] = offset - initial;
            oldTShift.push(state.tShift[nextLine]);
            state.tShift[nextLine] = pos - state.bMarks[nextLine];
            continue;
          }
          if (lastLineEmpty) break;
          let terminate = false;
          for (let i = 0, l = terminatorRules.length; i < l; i++) if (terminatorRules[i](state, nextLine, endLine, true)) {
            terminate = true;
            break;
          }
          if (terminate) {
            state.lineMax = nextLine;
            if (state.blkIndent !== 0) {
              oldBMarks.push(state.bMarks[nextLine]);
              oldBSCount.push(state.bsCount[nextLine]);
              oldTShift.push(state.tShift[nextLine]);
              oldSCount.push(state.sCount[nextLine]);
              state.sCount[nextLine] -= state.blkIndent;
            }
            break;
          }
          oldBMarks.push(state.bMarks[nextLine]);
          oldBSCount.push(state.bsCount[nextLine]);
          oldTShift.push(state.tShift[nextLine]);
          oldSCount.push(state.sCount[nextLine]);
          state.sCount[nextLine] = -1;
        }
        const oldIndent = state.blkIndent;
        state.blkIndent = 0;
        const token_o = state.push("blockquote_open", "blockquote", 1);
        token_o.markup = ">";
        const lines = [startLine, 0];
        token_o.map = lines;
        state.md.block.tokenize(state, startLine, nextLine);
        const token_c = state.push("blockquote_close", "blockquote", -1);
        token_c.markup = ">";
        state.lineMax = oldLineMax;
        state.parentType = oldParentType;
        lines[1] = state.line;
        for (let i = 0; i < oldTShift.length; i++) {
          state.bMarks[i + startLine] = oldBMarks[i];
          state.tShift[i + startLine] = oldTShift[i];
          state.sCount[i + startLine] = oldSCount[i];
          state.bsCount[i + startLine] = oldBSCount[i];
        }
        state.blkIndent = oldIndent;
        return true;
      }
      function hr(state, startLine, endLine, silent) {
        const max = state.eMarks[startLine];
        if (state.sCount[startLine] - state.blkIndent >= 4) return false;
        let pos = state.bMarks[startLine] + state.tShift[startLine];
        const marker = state.src.charCodeAt(pos++);
        if (marker !== 42 && marker !== 45 && marker !== 95) return false;
        let cnt = 1;
        while (pos < max) {
          const ch = state.src.charCodeAt(pos++);
          if (ch !== marker && !isSpace(ch)) return false;
          if (ch === marker) cnt++;
        }
        if (cnt < 3) return false;
        if (silent) return true;
        state.line = startLine + 1;
        const token = state.push("hr", "hr", 0);
        token.map = [startLine, state.line];
        token.markup = Array(cnt + 1).join(String.fromCharCode(marker));
        return true;
      }
      function skipBulletListMarker(state, startLine) {
        const max = state.eMarks[startLine];
        let pos = state.bMarks[startLine] + state.tShift[startLine];
        const marker = state.src.charCodeAt(pos++);
        if (marker !== 42 && marker !== 45 && marker !== 43) return -1;
        if (pos < max) {
          if (!isSpace(state.src.charCodeAt(pos))) return -1;
        }
        return pos;
      }
      function skipOrderedListMarker(state, startLine) {
        const start = state.bMarks[startLine] + state.tShift[startLine];
        const max = state.eMarks[startLine];
        let pos = start;
        if (pos + 1 >= max) return -1;
        let ch = state.src.charCodeAt(pos++);
        if (ch < 48 || ch > 57) return -1;
        for (; ; ) {
          if (pos >= max) return -1;
          ch = state.src.charCodeAt(pos++);
          if (ch >= 48 && ch <= 57) {
            if (pos - start >= 10) return -1;
            continue;
          }
          if (ch === 41 || ch === 46) break;
          return -1;
        }
        if (pos < max) {
          ch = state.src.charCodeAt(pos);
          if (!isSpace(ch)) return -1;
        }
        return pos;
      }
      function markTightParagraphs(state, idx) {
        const level = state.level + 2;
        for (let i = idx + 2, l = state.tokens.length - 2; i < l; i++) if (state.tokens[i].level === level && state.tokens[i].type === "paragraph_open") {
          state.tokens[i + 2].hidden = true;
          state.tokens[i].hidden = true;
          i += 2;
        }
      }
      function list(state, startLine, endLine, silent) {
        let max, pos, start, token;
        let nextLine = startLine;
        let tight = true;
        if (state.sCount[nextLine] - state.blkIndent >= 4) return false;
        if (state.listIndent >= 0 && state.sCount[nextLine] - state.listIndent >= 4 && state.sCount[nextLine] < state.blkIndent) return false;
        let isTerminatingParagraph = false;
        if (silent && state.parentType === "paragraph") {
          if (state.sCount[nextLine] >= state.blkIndent) isTerminatingParagraph = true;
        }
        let isOrdered;
        let markerValue;
        let posAfterMarker;
        if ((posAfterMarker = skipOrderedListMarker(state, nextLine)) >= 0) {
          isOrdered = true;
          start = state.bMarks[nextLine] + state.tShift[nextLine];
          markerValue = Number(state.src.slice(start, posAfterMarker - 1));
          if (isTerminatingParagraph && markerValue !== 1) return false;
        } else if ((posAfterMarker = skipBulletListMarker(state, nextLine)) >= 0) isOrdered = false;
        else return false;
        if (isTerminatingParagraph) {
          if (state.skipSpaces(posAfterMarker) >= state.eMarks[nextLine]) return false;
        }
        if (silent) return true;
        const markerCharCode = state.src.charCodeAt(posAfterMarker - 1);
        const listTokIdx = state.tokens.length;
        if (isOrdered) {
          token = state.push("ordered_list_open", "ol", 1);
          if (markerValue !== 1) token.attrs = [["start", markerValue]];
        } else token = state.push("bullet_list_open", "ul", 1);
        const listLines = [nextLine, 0];
        token.map = listLines;
        token.markup = String.fromCharCode(markerCharCode);
        let prevEmptyEnd = false;
        const terminatorRules = state.md.block.ruler.getRules("list");
        const oldParentType = state.parentType;
        state.parentType = "list";
        while (nextLine < endLine) {
          pos = posAfterMarker;
          max = state.eMarks[nextLine];
          const initial = state.sCount[nextLine] + posAfterMarker - (state.bMarks[nextLine] + state.tShift[nextLine]);
          let offset = initial;
          while (pos < max) {
            const ch = state.src.charCodeAt(pos);
            if (ch === 9) offset += 4 - (offset + state.bsCount[nextLine]) % 4;
            else if (ch === 32) offset++;
            else break;
            pos++;
          }
          const contentStart = pos;
          let indentAfterMarker;
          if (contentStart >= max) indentAfterMarker = 1;
          else indentAfterMarker = offset - initial;
          if (indentAfterMarker > 4) indentAfterMarker = 1;
          const indent = initial + indentAfterMarker;
          token = state.push("list_item_open", "li", 1);
          token.markup = String.fromCharCode(markerCharCode);
          const itemLines = [nextLine, 0];
          token.map = itemLines;
          if (isOrdered) token.info = state.src.slice(start, posAfterMarker - 1);
          const oldTight = state.tight;
          const oldTShift = state.tShift[nextLine];
          const oldSCount = state.sCount[nextLine];
          const oldListIndent = state.listIndent;
          state.listIndent = state.blkIndent;
          state.blkIndent = indent;
          state.tight = true;
          state.tShift[nextLine] = contentStart - state.bMarks[nextLine];
          state.sCount[nextLine] = offset;
          if (contentStart >= max && state.isEmpty(nextLine + 1)) state.line = Math.min(state.line + 2, endLine);
          else state.md.block.tokenize(state, nextLine, endLine, true);
          if (!state.tight || prevEmptyEnd) tight = false;
          prevEmptyEnd = state.line - nextLine > 1 && state.isEmpty(state.line - 1);
          state.blkIndent = state.listIndent;
          state.listIndent = oldListIndent;
          state.tShift[nextLine] = oldTShift;
          state.sCount[nextLine] = oldSCount;
          state.tight = oldTight;
          token = state.push("list_item_close", "li", -1);
          token.markup = String.fromCharCode(markerCharCode);
          nextLine = state.line;
          itemLines[1] = nextLine;
          if (nextLine >= endLine) break;
          if (state.sCount[nextLine] < state.blkIndent) break;
          if (state.sCount[nextLine] - state.blkIndent >= 4) break;
          let terminate = false;
          for (let i = 0, l = terminatorRules.length; i < l; i++) if (terminatorRules[i](state, nextLine, endLine, true)) {
            terminate = true;
            break;
          }
          if (terminate) break;
          if (isOrdered) {
            posAfterMarker = skipOrderedListMarker(state, nextLine);
            if (posAfterMarker < 0) break;
            start = state.bMarks[nextLine] + state.tShift[nextLine];
          } else {
            posAfterMarker = skipBulletListMarker(state, nextLine);
            if (posAfterMarker < 0) break;
          }
          if (markerCharCode !== state.src.charCodeAt(posAfterMarker - 1)) break;
        }
        if (isOrdered) token = state.push("ordered_list_close", "ol", -1);
        else token = state.push("bullet_list_close", "ul", -1);
        token.markup = String.fromCharCode(markerCharCode);
        listLines[1] = nextLine;
        state.line = nextLine;
        state.parentType = oldParentType;
        if (tight) markTightParagraphs(state, listTokIdx);
        return true;
      }
      var MAX_LABEL_LENGTH = 999;
      function countCodePoints(str) {
        let length = str.length;
        for (let i = 0; i < str.length - 1; i++) {
          const high = str.charCodeAt(i);
          if (high < 55296 || high > 56319) continue;
          const low = str.charCodeAt(i + 1);
          if (low >= 56320 && low <= 57343) {
            length--;
            i++;
          }
        }
        return length;
      }
      function lineEnd(state, line) {
        return Math.min(state.eMarks[line] + 1, state.src.length);
      }
      function getNextLinePos(state, nextLine) {
        const endLine = state.lineMax;
        if (nextLine >= endLine || state.isEmpty(nextLine)) return -1;
        let isContinuation = false;
        if (state.sCount[nextLine] - state.blkIndent > 3) isContinuation = true;
        if (state.sCount[nextLine] < 0) isContinuation = true;
        if (!isContinuation) {
          const terminatorRules = state.md.block.ruler.getRules("reference");
          const oldParentType = state.parentType;
          state.parentType = "reference";
          let terminate = false;
          for (let i = 0, l = terminatorRules.length; i < l; i++) if (terminatorRules[i](state, nextLine, endLine, true)) {
            terminate = true;
            break;
          }
          state.parentType = oldParentType;
          if (terminate) return -1;
        }
        return state.bMarks[nextLine] + state.tShift[nextLine];
      }
      function reference(state, startLine, _endLine, silent) {
        const src = state.src;
        let pos = state.bMarks[startLine] + state.tShift[startLine];
        let nextLine = startLine + 1;
        if (state.sCount[startLine] - state.blkIndent >= 4) return false;
        if (src.charCodeAt(pos) !== 91) return false;
        let max = lineEnd(state, startLine);
        let rawLabel = "";
        let labelEnd = -1;
        let segmentStart = ++pos;
        while (pos < max) {
          if (rawLabel.length + pos - segmentStart > MAX_LABEL_LENGTH * 2) return false;
          let ch = src.charCodeAt(pos);
          if (ch === 91) return false;
          if (ch === 93) {
            labelEnd = pos;
            break;
          }
          if (ch === 92) ch = src.charCodeAt(++pos);
          if (ch === 10 && pos < max) {
            const nextPos = getNextLinePos(state, nextLine);
            if (nextPos < 0) return false;
            rawLabel += src.slice(segmentStart, max);
            pos = segmentStart = nextPos;
            max = lineEnd(state, nextLine++);
            continue;
          }
          pos++;
        }
        if (labelEnd < 0 || src.charCodeAt(labelEnd + 1) !== 58) return false;
        rawLabel += src.slice(segmentStart, labelEnd);
        if (rawLabel.length > MAX_LABEL_LENGTH && countCodePoints(rawLabel) > MAX_LABEL_LENGTH) return false;
        pos = labelEnd + 2;
        while (pos < max) {
          const ch = src.charCodeAt(pos);
          if (ch === 10) {
            const nextPos = getNextLinePos(state, nextLine);
            if (nextPos < 0) break;
            pos = nextPos;
            max = lineEnd(state, nextLine++);
          } else if (isSpace(ch)) pos++;
          else break;
        }
        const destRes = state.md.helpers.parseLinkDestination(src, pos, max);
        if (!destRes.ok) return false;
        const href = state.md.normalizeLink(destRes.str);
        if (!state.md.validateLink(href)) return false;
        pos = destRes.pos;
        const destEndPos = pos;
        const destEndMax = max;
        const destEndLineNo = nextLine;
        while (pos < max) {
          const ch = src.charCodeAt(pos);
          if (ch === 10) {
            const nextPos = getNextLinePos(state, nextLine);
            if (nextPos < 0) break;
            pos = nextPos;
            max = lineEnd(state, nextLine++);
          } else if (isSpace(ch)) pos++;
          else break;
        }
        const titleStart = pos;
        let titleRes = state.md.helpers.parseLinkTitle(src, pos, max);
        while (titleRes.can_continue) {
          const nextPos = getNextLinePos(state, nextLine);
          if (nextPos < 0) break;
          pos = nextPos;
          max = lineEnd(state, nextLine++);
          titleRes = state.md.helpers.parseLinkTitle(src, pos, max, titleRes);
        }
        let title;
        if (titleStart !== destEndPos && titleRes.ok) {
          title = titleRes.str;
          pos = titleRes.pos;
        } else {
          title = "";
          pos = destEndPos;
          max = destEndMax;
          nextLine = destEndLineNo;
        }
        while (pos < max) {
          if (!isSpace(src.charCodeAt(pos))) break;
          pos++;
        }
        if (pos < max && src.charCodeAt(pos) !== 10) {
          if (title) {
            title = "";
            pos = destEndPos;
            max = destEndMax;
            nextLine = destEndLineNo;
            while (pos < max) {
              if (!isSpace(src.charCodeAt(pos))) break;
              pos++;
            }
          }
        }
        if (pos < max && src.charCodeAt(pos) !== 10) return false;
        const label = normalizeReference(rawLabel);
        if (!label) return false;
        if (silent) return true;
        if (typeof state.env.references === "undefined") state.env.references = {};
        if (typeof state.env.references[label] === "undefined") state.env.references[label] = {
          title,
          href
        };
        state.line = nextLine;
        return true;
      }
      var html_blocks_default = [
        "address",
        "article",
        "aside",
        "base",
        "basefont",
        "blockquote",
        "body",
        "caption",
        "center",
        "col",
        "colgroup",
        "dd",
        "details",
        "dialog",
        "dir",
        "div",
        "dl",
        "dt",
        "fieldset",
        "figcaption",
        "figure",
        "footer",
        "form",
        "frame",
        "frameset",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "head",
        "header",
        "hr",
        "html",
        "iframe",
        "legend",
        "li",
        "link",
        "main",
        "menu",
        "menuitem",
        "nav",
        "noframes",
        "ol",
        "optgroup",
        "option",
        "p",
        "param",
        "search",
        "section",
        "summary",
        "table",
        "tbody",
        "td",
        "tfoot",
        "th",
        "thead",
        "title",
        "tr",
        "track",
        "ul"
      ];
      var attr_name = "[a-zA-Z_:][a-zA-Z0-9:._-]*";
      var attr_value = `(?:[^"'=<>\`\\x00-\\x20]+|'[^']*'|"[^"]*")`;
      var ws = "[ \\t\\n\\r]";
      var open_tag = `<[A-Za-z][A-Za-z0-9\\-]*${`(?:${ws}+${attr_name}(?:${ws}*=${ws}*${attr_value})?)`}*${ws}*\\/?>`;
      var close_tag = `<\\/[A-Za-z][A-Za-z0-9\\-]*${ws}*>`;
      new RegExp("^(?:" + open_tag + "|" + close_tag + "|<!---?>|<!--(?:[^-]|-[^-]|--[^>])*-->|<[?][\\s\\S]*?[?]>|<![A-Za-z][^>]*>|<!\\[CDATA\\[[\\s\\S]*?\\]\\]>)");
      var HTML_OPEN_CLOSE_TAG_RE = new RegExp("^(?:" + open_tag + "|" + close_tag + ")");
      var HTML_SEQUENCES = [
        [
          /^<(script|pre|style|textarea)(?=(\s|>|$))/i,
          /<\/(script|pre|style|textarea)>/i,
          true
        ],
        [
          /^<!--/,
          /-->/,
          true
        ],
        [
          /^<\?/,
          /\?>/,
          true
        ],
        [
          /^<![A-Za-z]/,
          />/,
          true
        ],
        [
          /^<!\[CDATA\[/,
          /\]\]>/,
          true
        ],
        [
          new RegExp("^</?(" + html_blocks_default.join("|") + ")(?=(\\s|/?>|$))", "i"),
          /^$/,
          true
        ],
        [
          new RegExp(HTML_OPEN_CLOSE_TAG_RE.source + "\\s*$"),
          /^$/,
          false
        ]
      ];
      function html_block(state, startLine, endLine, silent) {
        let pos = state.bMarks[startLine] + state.tShift[startLine];
        let max = state.eMarks[startLine];
        if (state.sCount[startLine] - state.blkIndent >= 4) return false;
        if (!state.md.options.html) return false;
        if (state.src.charCodeAt(pos) !== 60) return false;
        let lineText = state.src.slice(pos, max);
        let i = 0;
        for (; i < HTML_SEQUENCES.length; i++) if (HTML_SEQUENCES[i][0].test(lineText)) break;
        if (i === HTML_SEQUENCES.length) return false;
        if (silent) return HTML_SEQUENCES[i][2];
        let nextLine = startLine + 1;
        const endsOnBlankLine = HTML_SEQUENCES[i][1].test("");
        if (!HTML_SEQUENCES[i][1].test(lineText)) for (; nextLine < endLine; nextLine++) {
          if (state.sCount[nextLine] < state.blkIndent) {
            if (endsOnBlankLine || !state.isEmpty(nextLine)) break;
          }
          pos = state.bMarks[nextLine] + state.tShift[nextLine];
          max = state.eMarks[nextLine];
          lineText = state.src.slice(pos, max);
          if (HTML_SEQUENCES[i][1].test(lineText)) {
            if (lineText.length !== 0) nextLine++;
            break;
          }
        }
        state.line = nextLine;
        const token = state.push("html_block", "", 0);
        token.map = [startLine, nextLine];
        token.content = state.getLines(startLine, nextLine, state.blkIndent, true);
        return true;
      }
      function heading(state, startLine, endLine, silent) {
        let pos = state.bMarks[startLine] + state.tShift[startLine];
        let max = state.eMarks[startLine];
        if (state.sCount[startLine] - state.blkIndent >= 4) return false;
        let ch = state.src.charCodeAt(pos);
        if (ch !== 35 || pos >= max) return false;
        let level = 1;
        ch = state.src.charCodeAt(++pos);
        while (ch === 35 && pos < max && level <= 6) {
          level++;
          ch = state.src.charCodeAt(++pos);
        }
        if (level > 6 || pos < max && !isSpace(ch)) return false;
        if (silent) return true;
        max = state.skipSpacesBack(max, pos);
        const tmp = state.skipCharsBack(max, 35, pos);
        if (tmp > pos && isSpace(state.src.charCodeAt(tmp - 1))) max = tmp;
        state.line = startLine + 1;
        const token_o = state.push("heading_open", "h" + String(level), 1);
        token_o.markup = "########".slice(0, level);
        token_o.map = [startLine, state.line];
        const token_i = state.push("inline", "", 0);
        token_i.content = asciiTrim(state.src.slice(pos, max));
        token_i.map = [startLine, state.line];
        token_i.children = [];
        const token_c = state.push("heading_close", "h" + String(level), -1);
        token_c.markup = "########".slice(0, level);
        return true;
      }
      function lheading(state, startLine, endLine) {
        const terminatorRules = state.md.block.ruler.getRules("paragraph");
        if (state.sCount[startLine] - state.blkIndent >= 4) return false;
        const oldParentType = state.parentType;
        state.parentType = "paragraph";
        let level = 0;
        let marker;
        let nextLine = startLine + 1;
        for (; nextLine < endLine && !state.isEmpty(nextLine); nextLine++) {
          if (state.sCount[nextLine] - state.blkIndent > 3) continue;
          if (state.sCount[nextLine] >= state.blkIndent) {
            let pos = state.bMarks[nextLine] + state.tShift[nextLine];
            const max = state.eMarks[nextLine];
            if (pos < max) {
              marker = state.src.charCodeAt(pos);
              if (marker === 45 || marker === 61) {
                pos = state.skipChars(pos, marker);
                pos = state.skipSpaces(pos);
                if (pos >= max) {
                  level = marker === 61 ? 1 : 2;
                  break;
                }
              }
            }
          }
          if (state.sCount[nextLine] < 0) continue;
          let terminate = false;
          for (let i = 0, l = terminatorRules.length; i < l; i++) if (terminatorRules[i](state, nextLine, endLine, true)) {
            terminate = true;
            break;
          }
          if (terminate) break;
        }
        if (!level) {
          state.parentType = oldParentType;
          return false;
        }
        const content = asciiTrim(state.getLines(startLine, nextLine, state.blkIndent, false));
        state.line = nextLine + 1;
        const token_o = state.push("heading_open", "h" + String(level), 1);
        token_o.markup = String.fromCharCode(marker);
        token_o.map = [startLine, state.line];
        const token_i = state.push("inline", "", 0);
        token_i.content = content;
        token_i.map = [startLine, state.line - 1];
        token_i.children = [];
        const token_c = state.push("heading_close", "h" + String(level), -1);
        token_c.markup = String.fromCharCode(marker);
        state.parentType = oldParentType;
        return true;
      }
      function paragraph(state, startLine, endLine) {
        const terminatorRules = state.md.block.ruler.getRules("paragraph");
        const oldParentType = state.parentType;
        let nextLine = startLine + 1;
        state.parentType = "paragraph";
        for (; nextLine < endLine && !state.isEmpty(nextLine); nextLine++) {
          if (state.sCount[nextLine] - state.blkIndent > 3) continue;
          if (state.sCount[nextLine] < 0) continue;
          let terminate = false;
          for (let i = 0, l = terminatorRules.length; i < l; i++) if (terminatorRules[i](state, nextLine, endLine, true)) {
            terminate = true;
            break;
          }
          if (terminate) break;
        }
        const content = asciiTrim(state.getLines(startLine, nextLine, state.blkIndent, false));
        state.line = nextLine;
        const token_o = state.push("paragraph_open", "p", 1);
        token_o.map = [startLine, state.line];
        const token_i = state.push("inline", "", 0);
        token_i.content = content;
        token_i.map = [startLine, state.line];
        token_i.children = [];
        state.push("paragraph_close", "p", -1);
        state.parentType = oldParentType;
        return true;
      }
      var _rules$1 = [
        [
          "table",
          table,
          ["paragraph", "reference"]
        ],
        ["code", code],
        [
          "fence",
          fence,
          [
            "paragraph",
            "reference",
            "blockquote",
            "list"
          ]
        ],
        [
          "blockquote",
          blockquote,
          [
            "paragraph",
            "reference",
            "blockquote",
            "list"
          ]
        ],
        [
          "hr",
          hr,
          [
            "paragraph",
            "reference",
            "blockquote",
            "list"
          ]
        ],
        [
          "list",
          list,
          [
            "paragraph",
            "reference",
            "blockquote"
          ]
        ],
        ["reference", reference],
        [
          "html_block",
          html_block,
          [
            "paragraph",
            "reference",
            "blockquote"
          ]
        ],
        [
          "heading",
          heading,
          [
            "paragraph",
            "reference",
            "blockquote"
          ]
        ],
        ["lheading", lheading],
        ["paragraph", paragraph]
      ];
      function ParserBlock() {
        this.ruler = new Ruler();
        for (let i = 0; i < _rules$1.length; i++) this.ruler.push(_rules$1[i][0], _rules$1[i][1], { alt: (_rules$1[i][2] || []).slice() });
      }
      ParserBlock.prototype.tokenize = function(state, startLine, endLine) {
        const rules = this.ruler.getRules("");
        const len = rules.length;
        const maxNesting = state.md.options.maxNesting;
        let line = startLine;
        let hasEmptyLines = false;
        while (line < endLine) {
          state.line = line = state.skipEmptyLines(line);
          if (line >= endLine) break;
          if (state.sCount[line] < state.blkIndent) break;
          if (state.level >= maxNesting) {
            state.line = endLine;
            break;
          }
          const prevLine = state.line;
          let ok = false;
          for (let i = 0; i < len; i++) {
            ok = rules[i](state, line, endLine, false);
            if (ok) {
              if (prevLine >= state.line) throw new Error("block rule didn't increment state.line");
              break;
            }
          }
          if (!ok) throw new Error("none of the block rules matched");
          state.tight = !hasEmptyLines;
          if (state.isEmpty(state.line - 1)) hasEmptyLines = true;
          line = state.line;
          if (line < endLine && state.isEmpty(line)) {
            hasEmptyLines = true;
            line++;
            state.line = line;
          }
        }
      };
      ParserBlock.prototype.parse = function(src, md, env, outTokens) {
        if (!src) return;
        const state = new this.State(src, md, env, outTokens);
        this.tokenize(state, state.line, state.lineMax);
      };
      ParserBlock.prototype.State = StateBlock;
      function StateInline(src, md, env, outTokens) {
        this.src = src;
        this.env = env;
        this.md = md;
        this.tokens = outTokens;
        this.tokens_meta = Array(outTokens.length);
        this.pos = 0;
        this.posMax = this.src.length;
        this.level = 0;
        this.pending = "";
        this.pendingLevel = 0;
        this.cache = {};
        this.linkLabelEnds = void 0;
        this.imageLabelEnds = void 0;
        this.delimiters = [];
        this._prev_delimiters = [];
        this.backticks = {};
        this.backticksScanned = false;
        this.htmlCommentEnd = src.length;
        this.htmlCdataEnd = src.length;
        this.htmlPiEnd = src.length;
        this.htmlDeclarationEnd = src.length;
        this.linkLevel = 0;
      }
      StateInline.prototype.pushPending = function() {
        const token = new Token("text", "", 0);
        token.content = this.pending;
        token.level = this.pendingLevel;
        this.tokens.push(token);
        this.pending = "";
        return token;
      };
      StateInline.prototype.push = function(type, tag, nesting) {
        if (this.pending) this.pushPending();
        const token = new Token(type, tag, nesting);
        let token_meta = null;
        if (nesting < 0) {
          this.level--;
          this.delimiters = this._prev_delimiters.pop();
        }
        token.level = this.level;
        if (nesting > 0) {
          this.level++;
          this._prev_delimiters.push(this.delimiters);
          this.delimiters = [];
          token_meta = { delimiters: this.delimiters };
        }
        this.pendingLevel = this.level;
        this.tokens.push(token);
        this.tokens_meta.push(token_meta);
        return token;
      };
      StateInline.prototype.scanDelims = function(start, canSplitWord) {
        const max = this.posMax;
        const marker = this.src.charCodeAt(start);
        let lastChar;
        if (start === 0) lastChar = 32;
        else if (start === 1) {
          lastChar = this.src.charCodeAt(0);
          if ((lastChar & 63488) === 55296) lastChar = 65533;
        } else {
          lastChar = this.src.charCodeAt(start - 1);
          if ((lastChar & 64512) === 56320) {
            const highSurr = this.src.charCodeAt(start - 2);
            lastChar = (highSurr & 64512) === 55296 ? 65536 + (highSurr - 55296 << 10) + (lastChar - 56320) : 65533;
          } else if ((lastChar & 64512) === 55296) lastChar = 65533;
        }
        let pos = start;
        while (pos < max && this.src.charCodeAt(pos) === marker) pos++;
        const count = pos - start;
        let nextChar = pos < max ? this.src.charCodeAt(pos) : 32;
        if ((nextChar & 64512) === 55296) {
          const lowSurr = this.src.charCodeAt(pos + 1);
          nextChar = (lowSurr & 64512) === 56320 ? 65536 + (nextChar - 55296 << 10) + (lowSurr - 56320) : 65533;
        } else if ((nextChar & 64512) === 56320) nextChar = 65533;
        const isLastPunctChar = isMdAsciiPunct(lastChar) || isPunctCharCode(lastChar);
        const isNextPunctChar = isMdAsciiPunct(nextChar) || isPunctCharCode(nextChar);
        const isLastWhiteSpace = isWhiteSpace(lastChar);
        const isNextWhiteSpace = isWhiteSpace(nextChar);
        const left_flanking = !isNextWhiteSpace && (!isNextPunctChar || isLastWhiteSpace || isLastPunctChar);
        const right_flanking = !isLastWhiteSpace && (!isLastPunctChar || isNextWhiteSpace || isNextPunctChar);
        return {
          can_open: left_flanking && (canSplitWord || !right_flanking || isLastPunctChar),
          can_close: right_flanking && (canSplitWord || !left_flanking || isNextPunctChar),
          length: count
        };
      };
      StateInline.prototype.Token = Token;
      function isTerminatorChar(ch) {
        switch (ch) {
          case 10:
          case 33:
          case 35:
          case 36:
          case 37:
          case 38:
          case 42:
          case 43:
          case 45:
          case 58:
          case 60:
          case 61:
          case 62:
          case 64:
          case 91:
          case 92:
          case 93:
          case 94:
          case 95:
          case 96:
          case 123:
          case 125:
          case 126:
            return true;
          default:
            return false;
        }
      }
      function text(state, silent) {
        let pos = state.pos;
        while (pos < state.posMax && !isTerminatorChar(state.src.charCodeAt(pos))) pos++;
        if (pos === state.pos) return false;
        if (!silent) state.pending += state.src.slice(state.pos, pos);
        state.pos = pos;
        return true;
      }
      function isAsciiAlpha(code2) {
        return code2 >= 65 && code2 <= 90 || code2 >= 97 && code2 <= 122;
      }
      function isSchemeChar(code2) {
        return code2 >= 65 && code2 <= 90 || code2 >= 97 && code2 <= 122 || code2 >= 48 && code2 <= 57 || code2 === 43 || code2 === 45 || code2 === 46;
      }
      function linkify(state, silent) {
        if (silent) return false;
        if (!state.md.options.linkify) return false;
        if (state.linkLevel > 0) return false;
        const pos = state.pos;
        const max = state.posMax;
        if (pos + 3 > max) return false;
        if (state.src.charCodeAt(pos) !== 58) return false;
        if (state.src.charCodeAt(pos + 1) !== 47) return false;
        if (state.src.charCodeAt(pos + 2) !== 47) return false;
        const protoMin = pos - Math.min(10, state.pending.length, pos);
        let protoStart = pos;
        while (protoStart > protoMin && isSchemeChar(state.src.charCodeAt(protoStart - 1))) protoStart--;
        if (protoStart === pos || !isAsciiAlpha(state.src.charCodeAt(protoStart))) return false;
        const protoLength = pos - protoStart;
        const link2 = state.md.linkify.matchAtStart(state.src.slice(protoStart, max));
        if (!link2) return false;
        let url = link2.url;
        if (url.length <= protoLength) return false;
        let urlEnd = url.length;
        while (urlEnd > 0 && url.charCodeAt(urlEnd - 1) === 42) urlEnd--;
        if (urlEnd !== url.length) url = url.slice(0, urlEnd);
        const fullUrl = state.md.normalizeLink(url);
        if (!state.md.validateLink(fullUrl)) return false;
        state.pending = state.pending.slice(0, -protoLength);
        const token_o = state.push("link_open", "a", 1);
        token_o.attrs = [["href", fullUrl]];
        token_o.markup = "linkify";
        token_o.info = "auto";
        const token_t = state.push("text", "", 0);
        token_t.content = state.md.normalizeLinkText(url);
        const token_c = state.push("link_close", "a", -1);
        token_c.markup = "linkify";
        token_c.info = "auto";
        state.pos += url.length - protoLength;
        return true;
      }
      function newline(state, silent) {
        let pos = state.pos;
        if (state.src.charCodeAt(pos) !== 10) return false;
        const pmax = state.pending.length - 1;
        const max = state.posMax;
        if (!silent) if (pmax >= 0 && state.pending.charCodeAt(pmax) === 32) if (pmax >= 1 && state.pending.charCodeAt(pmax - 1) === 32) {
          let ws2 = pmax - 1;
          while (ws2 >= 1 && state.pending.charCodeAt(ws2 - 1) === 32) ws2--;
          state.pending = state.pending.slice(0, ws2);
          state.push("hardbreak", "br", 0);
        } else {
          state.pending = state.pending.slice(0, -1);
          state.push("softbreak", "br", 0);
        }
        else state.push("softbreak", "br", 0);
        pos++;
        while (pos < max && isSpace(state.src.charCodeAt(pos))) pos++;
        state.pos = pos;
        return true;
      }
      var ESCAPED = [];
      for (let i = 0; i < 256; i++) ESCAPED.push(0);
      "\\!\"#$%&'()*+,./:;<=>?@[]^_`{|}~-".split("").forEach(function(ch) {
        ESCAPED[ch.charCodeAt(0)] = 1;
      });
      function escape(state, silent) {
        let pos = state.pos;
        const max = state.posMax;
        if (state.src.charCodeAt(pos) !== 92) return false;
        pos++;
        if (pos >= max) return false;
        let ch1 = state.src.charCodeAt(pos);
        if (ch1 === 10) {
          if (!silent) state.push("hardbreak", "br", 0);
          pos++;
          while (pos < max) {
            ch1 = state.src.charCodeAt(pos);
            if (!isSpace(ch1)) break;
            pos++;
          }
          state.pos = pos;
          return true;
        }
        if (ch1 === 32) {
          if (!silent) {
            const token = state.push("text_special", "", 0);
            token.content = "\\";
            token.markup = "\\";
            token.info = "escape";
          }
          state.pos = pos;
          return true;
        }
        let escapedStr = state.src[pos];
        if (ch1 >= 55296 && ch1 <= 56319 && pos + 1 < max) {
          const ch2 = state.src.charCodeAt(pos + 1);
          if (ch2 >= 56320 && ch2 <= 57343) {
            escapedStr += state.src[pos + 1];
            pos++;
          }
        }
        const origStr = "\\" + escapedStr;
        if (!silent) {
          const token = state.push("text_special", "", 0);
          if (ch1 < 256 && ESCAPED[ch1] !== 0) token.content = escapedStr;
          else token.content = origStr;
          token.markup = origStr;
          token.info = "escape";
        }
        state.pos = pos + 1;
        return true;
      }
      function buildLastRuns(src) {
        const lastRuns = {};
        let pos = 0;
        while ((pos = src.indexOf("`", pos)) !== -1) {
          const start = pos;
          while (src.charCodeAt(++pos) === 96) ;
          lastRuns[pos - start] = start;
        }
        return lastRuns;
      }
      function backtick(state, silent) {
        var _state$backticks$open;
        const start = state.pos;
        if (state.src.charCodeAt(start) !== 96) return false;
        const max = state.posMax;
        let pos = start + 1;
        while (pos < max && state.src.charCodeAt(pos) === 96) pos++;
        const marker = state.src.slice(start, pos);
        const openerLength = marker.length;
        if (!state.backticksScanned) {
          state.backticks = buildLastRuns(state.src);
          state.backticksScanned = true;
        }
        if (((_state$backticks$open = state.backticks[openerLength]) !== null && _state$backticks$open !== void 0 ? _state$backticks$open : -1) >= pos) {
          let matchEnd = pos;
          let matchStart;
          while ((matchStart = state.src.indexOf("`", matchEnd)) !== -1 && matchStart < max) {
            matchEnd = matchStart + 1;
            while (state.src.charCodeAt(matchEnd) === 96) matchEnd++;
            if (matchEnd > max) break;
            if (matchEnd - matchStart === openerLength) {
              if (!silent) {
                const token = state.push("code_inline", "code", 0);
                token.markup = marker;
                token.content = state.src.slice(pos, matchStart).replace(/\n/g, " ").replace(/^ (.+) $/, "$1");
              }
              state.pos = matchEnd;
              return true;
            }
          }
        }
        if (!silent) state.pending += marker;
        state.pos = pos;
        return true;
      }
      function strikethrough_tokenize(state, silent) {
        const start = state.pos;
        const marker = state.src.charCodeAt(start);
        if (silent) return false;
        if (marker !== 126) return false;
        const scanned = state.scanDelims(state.pos, true);
        let len = scanned.length;
        const ch = String.fromCharCode(marker);
        if (len < 2) return false;
        let token;
        if (len % 2) {
          token = state.push("text", "", 0);
          token.content = ch;
          len--;
        }
        for (let i = 0; i < len; i += 2) {
          token = state.push("text", "", 0);
          token.content = ch + ch;
          state.delimiters.push({
            marker,
            length: 0,
            token: state.tokens.length - 1,
            end: -1,
            open: scanned.can_open,
            close: scanned.can_close
          });
        }
        state.pos += scanned.length;
        return true;
      }
      function postProcess$1(state, delimiters) {
        let token;
        const loneMarkers = [];
        const max = delimiters.length;
        for (let i = 0; i < max; i++) {
          const startDelim = delimiters[i];
          if (startDelim.marker !== 126) continue;
          if (startDelim.end === -1) continue;
          const endDelim = delimiters[startDelim.end];
          token = state.tokens[startDelim.token];
          token.type = "s_open";
          token.tag = "s";
          token.nesting = 1;
          token.markup = "~~";
          token.content = "";
          token = state.tokens[endDelim.token];
          token.type = "s_close";
          token.tag = "s";
          token.nesting = -1;
          token.markup = "~~";
          token.content = "";
          if (state.tokens[endDelim.token - 1].type === "text" && state.tokens[endDelim.token - 1].content === "~") loneMarkers.push(endDelim.token - 1);
        }
        while (loneMarkers.length) {
          const i = loneMarkers.pop();
          let j = i + 1;
          while (j < state.tokens.length && state.tokens[j].type === "s_close") j++;
          j--;
          if (i !== j) {
            token = state.tokens[j];
            state.tokens[j] = state.tokens[i];
            state.tokens[i] = token;
          }
        }
      }
      function strikethrough_postProcess(state) {
        const tokens_meta = state.tokens_meta;
        const max = state.tokens_meta.length;
        postProcess$1(state, state.delimiters);
        for (let curr = 0; curr < max; curr++) if (tokens_meta[curr] && tokens_meta[curr].delimiters) postProcess$1(state, tokens_meta[curr].delimiters);
      }
      var strikethrough_default = {
        tokenize: strikethrough_tokenize,
        postProcess: strikethrough_postProcess
      };
      function emphasis_tokenize(state, silent) {
        const start = state.pos;
        const marker = state.src.charCodeAt(start);
        if (silent) return false;
        if (marker !== 95 && marker !== 42) return false;
        const scanned = state.scanDelims(state.pos, marker === 42);
        for (let i = 0; i < scanned.length; i++) {
          const token = state.push("text", "", 0);
          token.content = String.fromCharCode(marker);
          state.delimiters.push({
            marker,
            length: scanned.length,
            token: state.tokens.length - 1,
            end: -1,
            open: scanned.can_open,
            close: scanned.can_close
          });
        }
        state.pos += scanned.length;
        return true;
      }
      function postProcess(state, delimiters) {
        const max = delimiters.length;
        for (let i = max - 1; i >= 0; i--) {
          const startDelim = delimiters[i];
          if (startDelim.marker !== 95 && startDelim.marker !== 42) continue;
          if (startDelim.end === -1) continue;
          const endDelim = delimiters[startDelim.end];
          const isStrong = i > 0 && delimiters[i - 1].end === startDelim.end + 1 && delimiters[i - 1].marker === startDelim.marker && delimiters[i - 1].token === startDelim.token - 1 && delimiters[startDelim.end + 1].token === endDelim.token + 1;
          const ch = String.fromCharCode(startDelim.marker);
          const token_o = state.tokens[startDelim.token];
          token_o.type = isStrong ? "strong_open" : "em_open";
          token_o.tag = isStrong ? "strong" : "em";
          token_o.nesting = 1;
          token_o.markup = isStrong ? ch + ch : ch;
          token_o.content = "";
          const token_c = state.tokens[endDelim.token];
          token_c.type = isStrong ? "strong_close" : "em_close";
          token_c.tag = isStrong ? "strong" : "em";
          token_c.nesting = -1;
          token_c.markup = isStrong ? ch + ch : ch;
          token_c.content = "";
          if (isStrong) {
            state.tokens[delimiters[i - 1].token].content = "";
            state.tokens[delimiters[startDelim.end + 1].token].content = "";
            i--;
          }
        }
      }
      function emphasis_post_process(state) {
        const tokens_meta = state.tokens_meta;
        const max = state.tokens_meta.length;
        postProcess(state, state.delimiters);
        for (let curr = 0; curr < max; curr++) if (tokens_meta[curr] && tokens_meta[curr].delimiters) postProcess(state, tokens_meta[curr].delimiters);
      }
      var emphasis_default = {
        tokenize: emphasis_tokenize,
        postProcess: emphasis_post_process
      };
      function link(state, silent) {
        let code2, label, res, ref;
        let href = "";
        let title = "";
        let start = state.pos;
        let parseReference = true;
        if (state.src.charCodeAt(state.pos) !== 91) return false;
        const oldPos = state.pos;
        const max = state.posMax;
        const labelStart = state.pos + 1;
        const labelEnd = state.md.helpers.parseLinkLabel(state, state.pos, true);
        if (labelEnd < 0) return false;
        let pos = labelEnd + 1;
        if (pos < max && state.src.charCodeAt(pos) === 40) {
          parseReference = false;
          pos++;
          for (; pos < max; pos++) {
            code2 = state.src.charCodeAt(pos);
            if (!isSpace(code2) && code2 !== 10) break;
          }
          if (pos >= max) return false;
          start = pos;
          res = state.md.helpers.parseLinkDestination(state.src, pos, state.posMax);
          if (res.ok) {
            href = state.md.normalizeLink(res.str);
            if (state.md.validateLink(href)) pos = res.pos;
            else href = "";
            start = pos;
            for (; pos < max; pos++) {
              code2 = state.src.charCodeAt(pos);
              if (!isSpace(code2) && code2 !== 10) break;
            }
            res = state.md.helpers.parseLinkTitle(state.src, pos, state.posMax);
            if (pos < max && start !== pos && res.ok) {
              title = res.str;
              pos = res.pos;
              for (; pos < max; pos++) {
                code2 = state.src.charCodeAt(pos);
                if (!isSpace(code2) && code2 !== 10) break;
              }
            }
          }
          if (pos >= max || state.src.charCodeAt(pos) !== 41) parseReference = true;
          pos++;
        }
        if (parseReference) {
          if (typeof state.env.references === "undefined") return false;
          if (pos < max && state.src.charCodeAt(pos) === 91) {
            let end = pos + 1;
            let escaped = false;
            for (let length = 0; end < max && length <= 999; length++) {
              code2 = state.src.charCodeAt(end);
              if (!escaped && code2 === 91) break;
              if (!escaped && code2 === 93) {
                label = state.src.slice(pos + 1, end);
                pos = end + 1;
                break;
              }
              escaped = !escaped && code2 === 92;
              end++;
              if (code2 >= 55296 && code2 <= 56319 && end < max) {
                const low = state.src.charCodeAt(end);
                if (low >= 56320 && low <= 57343) end++;
              }
            }
          }
          if (label === void 0) pos = labelEnd + 1;
          if (!label) {
            if (labelEnd - labelStart > 999 * 2) return false;
            if (labelEnd - labelStart > 999) {
              let length = 0;
              for (let i = labelStart; i < labelEnd; i++) {
                if (++length > 999) return false;
                if (state.src.codePointAt(i) > 65535) i++;
              }
            }
            label = state.src.slice(labelStart, labelEnd);
          }
          ref = state.env.references[normalizeReference(label)];
          if (!ref) {
            state.pos = oldPos;
            return false;
          }
          href = ref.href;
          title = ref.title;
          if (state.env.referenceBudget !== void 0) {
            var _title$length;
            const cost = href.length + ((_title$length = title === null || title === void 0 ? void 0 : title.length) !== null && _title$length !== void 0 ? _title$length : 0);
            if (cost > state.env.referenceBudget) {
              state.pos = oldPos;
              return false;
            }
            if (!silent) state.env.referenceBudget -= cost;
          }
        }
        if (!silent) {
          state.pos = labelStart;
          state.posMax = labelEnd;
          const token_o = state.push("link_open", "a", 1);
          const attrs = [["href", href]];
          token_o.attrs = attrs;
          if (title) attrs.push(["title", title]);
          state.linkLevel++;
          state.md.inline.tokenize(state);
          state.linkLevel--;
          state.push("link_close", "a", -1);
        }
        state.pos = pos;
        state.posMax = max;
        return true;
      }
      function image(state, silent) {
        let code2, label, pos, ref, res, title, start;
        let href = "";
        const oldPos = state.pos;
        const max = state.posMax;
        if (state.src.charCodeAt(state.pos) !== 33) return false;
        if (state.src.charCodeAt(state.pos + 1) !== 91) return false;
        const labelStart = state.pos + 2;
        const labelEnd = state.md.helpers.parseLinkLabel(state, state.pos + 1, false);
        if (labelEnd < 0) return false;
        pos = labelEnd + 1;
        if (pos < max && state.src.charCodeAt(pos) === 40) {
          pos++;
          for (; pos < max; pos++) {
            code2 = state.src.charCodeAt(pos);
            if (!isSpace(code2) && code2 !== 10) break;
          }
          if (pos >= max) return false;
          start = pos;
          res = state.md.helpers.parseLinkDestination(state.src, pos, state.posMax);
          if (res.ok) {
            href = state.md.normalizeLink(res.str);
            if (state.md.validateLink(href)) pos = res.pos;
            else href = "";
          }
          start = pos;
          for (; pos < max; pos++) {
            code2 = state.src.charCodeAt(pos);
            if (!isSpace(code2) && code2 !== 10) break;
          }
          res = state.md.helpers.parseLinkTitle(state.src, pos, state.posMax);
          if (pos < max && start !== pos && res.ok) {
            title = res.str;
            pos = res.pos;
            for (; pos < max; pos++) {
              code2 = state.src.charCodeAt(pos);
              if (!isSpace(code2) && code2 !== 10) break;
            }
          } else title = "";
          if (pos >= max || state.src.charCodeAt(pos) !== 41) {
            state.pos = oldPos;
            return false;
          }
          pos++;
        } else {
          if (typeof state.env.references === "undefined") return false;
          if (pos < max && state.src.charCodeAt(pos) === 91) {
            let end = pos + 1;
            let escaped = false;
            for (let length = 0; end < max && length <= 999; length++) {
              code2 = state.src.charCodeAt(end);
              if (!escaped && code2 === 91) break;
              if (!escaped && code2 === 93) {
                label = state.src.slice(pos + 1, end);
                pos = end + 1;
                break;
              }
              escaped = !escaped && code2 === 92;
              end++;
              if (code2 >= 55296 && code2 <= 56319 && end < max) {
                const low = state.src.charCodeAt(end);
                if (low >= 56320 && low <= 57343) end++;
              }
            }
          }
          if (!label) {
            if (labelEnd - labelStart > 999 * 2) return false;
            if (labelEnd - labelStart > 999) {
              let length = 0;
              for (let i = labelStart; i < labelEnd; i++) {
                if (++length > 999) return false;
                if (state.src.codePointAt(i) > 65535) i++;
              }
            }
            label = state.src.slice(labelStart, labelEnd);
          }
          ref = state.env.references[normalizeReference(label)];
          if (!ref) {
            state.pos = oldPos;
            return false;
          }
          href = ref.href;
          title = ref.title;
          if (state.env.referenceBudget !== void 0) {
            var _title$length;
            const cost = href.length + ((_title$length = title === null || title === void 0 ? void 0 : title.length) !== null && _title$length !== void 0 ? _title$length : 0);
            if (cost > state.env.referenceBudget) {
              state.pos = oldPos;
              return false;
            }
            if (!silent) state.env.referenceBudget -= cost;
          }
        }
        if (!silent) {
          const token = state.push("image", "img", 0);
          const attrs = [["src", href], ["alt", ""]];
          token.attrs = attrs;
          token.children = [];
          token.content = state.src.slice(labelStart, labelEnd);
          if (labelStart < labelEnd) {
            const { tokens, tokens_meta, delimiters, _prev_delimiters, level, linkLevel } = state;
            state.pos = labelStart;
            state.posMax = labelEnd;
            state.tokens = token.children;
            state.tokens_meta = [];
            state.delimiters = [];
            state._prev_delimiters = [];
            state.level = state.pendingLevel = 0;
            state.linkLevel = 0;
            state.md.inline.tokenize(state);
            for (const rule of state.md.inline.ruler2.getRules("")) rule(state);
            state.tokens = tokens;
            state.tokens_meta = tokens_meta;
            state.delimiters = delimiters;
            state._prev_delimiters = _prev_delimiters;
            state.level = state.pendingLevel = level;
            state.linkLevel = linkLevel;
          }
          if (title) attrs.push(["title", title]);
        }
        state.pos = pos;
        state.posMax = max;
        return true;
      }
      var EMAIL_RE = /^([a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*)$/;
      var AUTOLINK_RE = /^([a-zA-Z][a-zA-Z0-9+.-]{1,31}):([^<>\x00-\x20]*)$/;
      function autolink(state, silent) {
        let pos = state.pos;
        if (state.src.charCodeAt(pos) !== 60) return false;
        const start = state.pos;
        const max = state.posMax;
        for (; ; ) {
          if (++pos >= max) return false;
          const ch = state.src.charCodeAt(pos);
          if (ch === 60) return false;
          if (ch === 62) break;
        }
        const url = state.src.slice(start + 1, pos);
        if (AUTOLINK_RE.test(url)) {
          const fullUrl = state.md.normalizeLink(url);
          if (!state.md.validateLink(fullUrl)) return false;
          if (!silent) {
            const token_o = state.push("link_open", "a", 1);
            token_o.attrs = [["href", fullUrl]];
            token_o.markup = "autolink";
            token_o.info = "auto";
            const token_t = state.push("text", "", 0);
            token_t.content = state.md.normalizeLinkText(url);
            const token_c = state.push("link_close", "a", -1);
            token_c.markup = "autolink";
            token_c.info = "auto";
          }
          state.pos += url.length + 2;
          return true;
        }
        if (EMAIL_RE.test(url)) {
          const fullUrl = state.md.normalizeLink("mailto:" + url);
          if (!state.md.validateLink(fullUrl)) return false;
          if (!silent) {
            const token_o = state.push("link_open", "a", 1);
            token_o.attrs = [["href", fullUrl]];
            token_o.markup = "autolink";
            token_o.info = "auto";
            const token_t = state.push("text", "", 0);
            token_t.content = state.md.normalizeLinkText(url);
            const token_c = state.push("link_close", "a", -1);
            token_c.markup = "autolink";
            token_c.info = "auto";
          }
          state.pos += url.length + 2;
          return true;
        }
        return false;
      }
      function isLinkOpen(str) {
        return /^<a[>\s]/i.test(str);
      }
      function isLinkClose(str) {
        return /^<\/a\s*>/i.test(str);
      }
      function isLetter(ch) {
        const lc = ch | 32;
        return lc >= 97 && lc <= 122;
      }
      function scanSpecial(state, pos) {
        const src = state.src;
        if (src.startsWith("<!--", pos)) {
          const start = pos + 4;
          if (src.startsWith(">", start)) return start + 1;
          if (src.startsWith("->", start)) return start + 2;
          if (start > state.htmlCommentEnd) return -1;
          const end = src.indexOf("-->", start);
          if (end >= 0) return end + 3;
          state.htmlCommentEnd = src.lastIndexOf("-->", start - 1);
        } else if (src.startsWith("<![CDATA[", pos)) {
          const start = pos + 9;
          if (start > state.htmlCdataEnd) return -1;
          const end = src.indexOf("]]>", start);
          if (end >= 0) return end + 3;
          state.htmlCdataEnd = src.lastIndexOf("]]>", start - 1);
        } else if (src.charCodeAt(pos + 1) === 63) {
          const start = pos + 2;
          if (start > state.htmlPiEnd) return -1;
          const end = src.indexOf("?>", start);
          if (end >= 0) return end + 2;
          state.htmlPiEnd = src.lastIndexOf("?>", start - 1);
        } else if (isLetter(src.charCodeAt(pos + 2))) {
          const start = pos + 3;
          if (start > state.htmlDeclarationEnd) return -1;
          const end = src.indexOf(">", start);
          if (end >= 0) return end + 1;
          state.htmlDeclarationEnd = src.lastIndexOf(">", start - 1);
        }
        return -1;
      }
      function html_inline(state, silent) {
        if (!state.md.options.html) return false;
        const max = state.posMax;
        const pos = state.pos;
        if (state.src.charCodeAt(pos) !== 60 || pos + 2 >= max) return false;
        let end;
        const ch = state.src.charCodeAt(pos + 1);
        if (ch === 33 || ch === 63) end = scanSpecial(state, pos);
        else if (ch === 47 || isLetter(ch)) {
          const match = state.src.slice(pos).match(HTML_OPEN_CLOSE_TAG_RE);
          end = match ? pos + match[0].length : -1;
        } else return false;
        if (end < 0) return false;
        if (!silent) {
          const token = state.push("html_inline", "", 0);
          token.content = state.src.slice(pos, end);
          if (isLinkOpen(token.content)) state.linkLevel++;
          if (isLinkClose(token.content)) state.linkLevel--;
        }
        state.pos = end;
        return true;
      }
      var DIGITAL_RE = /^&#((?:x[a-f0-9]{1,6}|[0-9]{1,7}));/i;
      var NAMED_RE = /^&([a-z][a-z0-9]{1,31});/i;
      function entity(state, silent) {
        const pos = state.pos;
        const max = state.posMax;
        if (state.src.charCodeAt(pos) !== 38) return false;
        if (pos + 1 >= max) return false;
        if (state.src.charCodeAt(pos + 1) === 35) {
          const match = state.src.slice(pos).match(DIGITAL_RE);
          if (match) {
            if (!silent) {
              const code2 = match[1][0].toLowerCase() === "x" ? parseInt(match[1].slice(1), 16) : parseInt(match[1], 10);
              const token = state.push("text_special", "", 0);
              token.content = isValidEntityCode(code2) ? fromCodePoint(code2) : fromCodePoint(65533);
              token.markup = match[0];
              token.info = "entity";
            }
            state.pos += match[0].length;
            return true;
          }
        } else {
          const match = state.src.slice(pos).match(NAMED_RE);
          if (match) {
            const decoded = (0, entities.decodeHTMLStrict)(match[0]);
            if (decoded !== match[0]) {
              if (!silent) {
                const token = state.push("text_special", "", 0);
                token.content = decoded;
                token.markup = match[0];
                token.info = "entity";
              }
              state.pos += match[0].length;
              return true;
            }
          }
        }
        return false;
      }
      function processDelimiters(delimiters) {
        const openersBottom = {};
        const max = delimiters.length;
        if (!max) return;
        let headerIdx = 0;
        let lastTokenIdx = -2;
        const jumps = [];
        for (let closerIdx = 0; closerIdx < max; closerIdx++) {
          const closer = delimiters[closerIdx];
          jumps.push(0);
          if (delimiters[headerIdx].marker !== closer.marker || lastTokenIdx !== closer.token - 1) headerIdx = closerIdx;
          lastTokenIdx = closer.token;
          closer.length = closer.length || 0;
          if (!closer.close) continue;
          if (!openersBottom.hasOwnProperty(closer.marker)) openersBottom[closer.marker] = [
            -1,
            -1,
            -1,
            -1,
            -1,
            -1
          ];
          const minOpenerIdx = openersBottom[closer.marker][(closer.open ? 3 : 0) + closer.length % 3];
          let openerIdx = headerIdx - jumps[headerIdx] - 1;
          let newMinOpenerIdx = openerIdx;
          for (; openerIdx > minOpenerIdx; openerIdx -= jumps[openerIdx] + 1) {
            const opener = delimiters[openerIdx];
            if (opener.marker !== closer.marker) continue;
            if (opener.open && opener.end < 0) {
              let isOddMatch = false;
              if (opener.close || closer.open) {
                if ((opener.length + closer.length) % 3 === 0) {
                  if (opener.length % 3 !== 0 || closer.length % 3 !== 0) isOddMatch = true;
                }
              }
              if (!isOddMatch) {
                const lastJump = openerIdx > 0 && !delimiters[openerIdx - 1].open ? jumps[openerIdx - 1] + 1 : 0;
                jumps[closerIdx] = closerIdx - openerIdx + lastJump;
                jumps[openerIdx] = lastJump;
                closer.open = false;
                opener.end = closerIdx;
                opener.close = false;
                newMinOpenerIdx = -1;
                lastTokenIdx = -2;
                break;
              }
            }
          }
          if (newMinOpenerIdx !== -1) openersBottom[closer.marker][(closer.open ? 3 : 0) + (closer.length || 0) % 3] = newMinOpenerIdx;
        }
      }
      function link_pairs(state) {
        const tokens_meta = state.tokens_meta;
        const max = state.tokens_meta.length;
        processDelimiters(state.delimiters);
        for (let curr = 0; curr < max; curr++) if (tokens_meta[curr] && tokens_meta[curr].delimiters) processDelimiters(tokens_meta[curr].delimiters);
      }
      function fragments_join(state) {
        let curr, last;
        let level = 0;
        const tokens = state.tokens;
        const max = state.tokens.length;
        for (curr = last = 0; curr < max; curr++) {
          if (tokens[curr].nesting < 0) level--;
          tokens[curr].level = level;
          if (tokens[curr].nesting > 0) level++;
          if (tokens[curr].type === "text" && curr + 1 < max && tokens[curr + 1].type === "text") tokens[curr + 1].content = tokens[curr].content + tokens[curr + 1].content;
          else {
            if (curr !== last) tokens[last] = tokens[curr];
            last++;
          }
        }
        if (curr !== last) tokens.length = last;
      }
      var _rules = [
        ["text", text],
        ["linkify", linkify],
        ["newline", newline],
        ["escape", escape],
        ["backticks", backtick],
        ["strikethrough", strikethrough_default.tokenize],
        ["emphasis", emphasis_default.tokenize],
        ["link", link],
        ["image", image],
        ["autolink", autolink],
        ["html_inline", html_inline],
        ["entity", entity]
      ];
      var _rules2 = [
        ["balance_pairs", link_pairs],
        ["strikethrough", strikethrough_default.postProcess],
        ["emphasis", emphasis_default.postProcess],
        ["fragments_join", fragments_join]
      ];
      function ParserInline() {
        this.ruler = new Ruler();
        for (let i = 0; i < _rules.length; i++) this.ruler.push(_rules[i][0], _rules[i][1]);
        this.ruler2 = new Ruler();
        for (let i = 0; i < _rules2.length; i++) this.ruler2.push(_rules2[i][0], _rules2[i][1]);
      }
      ParserInline.prototype.skipToken = function(state) {
        const pos = state.pos;
        const rules = this.ruler.getRules("");
        const len = rules.length;
        const maxNesting = state.md.options.maxNesting;
        const cache = state.cache;
        if (typeof cache[pos] !== "undefined") {
          state.pos = cache[pos];
          return;
        }
        let ok = false;
        if (state.level < maxNesting) for (let i = 0; i < len; i++) {
          state.level++;
          ok = rules[i](state, true);
          state.level--;
          if (ok) {
            if (pos >= state.pos) throw new Error("inline rule didn't increment state.pos");
            break;
          }
        }
        else state.pos = state.posMax;
        if (!ok) state.pos++;
        cache[pos] = state.pos;
      };
      ParserInline.prototype.tokenize = function(state) {
        const rules = this.ruler.getRules("");
        const len = rules.length;
        const end = state.posMax;
        const maxNesting = state.md.options.maxNesting;
        while (state.pos < end) {
          const prevPos = state.pos;
          let ok = false;
          if (state.level < maxNesting) for (let i = 0; i < len; i++) {
            ok = rules[i](state, false);
            if (ok) {
              if (prevPos >= state.pos) throw new Error("inline rule didn't increment state.pos");
              break;
            }
          }
          if (ok) {
            if (state.pos >= end) break;
            continue;
          }
          state.pending += state.src[state.pos++];
        }
        if (state.pending) state.pushPending();
      };
      ParserInline.prototype.parse = function(str, md, env, outTokens) {
        const state = new this.State(str, md, env, outTokens);
        this.tokenize(state);
        const rules = this.ruler2.getRules("");
        const len = rules.length;
        for (let i = 0; i < len; i++) rules[i](state);
      };
      ParserInline.prototype.State = StateInline;
      var config = {
        default: {
          options: {
            html: false,
            xhtmlOut: false,
            breaks: false,
            langPrefix: "language-",
            linkify: false,
            typographer: false,
            quotes: "\u201C\u201D\u2018\u2019",
            highlight: null,
            maxNesting: 100
          },
          components: {
            core: {},
            block: {},
            inline: {}
          }
        },
        zero: {
          options: {
            html: false,
            xhtmlOut: false,
            breaks: false,
            langPrefix: "language-",
            linkify: false,
            typographer: false,
            quotes: "\u201C\u201D\u2018\u2019",
            highlight: null,
            maxNesting: 20
          },
          components: {
            core: { rules: [
              "normalize",
              "block",
              "inline",
              "text_join"
            ] },
            block: { rules: ["paragraph"] },
            inline: {
              rules: ["text"],
              rules2: ["balance_pairs", "fragments_join"]
            }
          }
        },
        commonmark: {
          options: {
            html: true,
            xhtmlOut: true,
            breaks: false,
            langPrefix: "language-",
            linkify: false,
            typographer: false,
            quotes: "\u201C\u201D\u2018\u2019",
            highlight: null,
            maxNesting: 20
          },
          components: {
            core: { rules: [
              "normalize",
              "block",
              "inline",
              "text_join"
            ] },
            block: { rules: [
              "blockquote",
              "code",
              "fence",
              "heading",
              "hr",
              "html_block",
              "lheading",
              "list",
              "reference",
              "paragraph"
            ] },
            inline: {
              rules: [
                "autolink",
                "backticks",
                "emphasis",
                "entity",
                "escape",
                "html_inline",
                "image",
                "link",
                "newline",
                "text"
              ],
              rules2: [
                "balance_pairs",
                "emphasis",
                "fragments_join"
              ]
            }
          }
        }
      };
      var BAD_PROTO_RE = /^(vbscript|javascript|file|data):/;
      var GOOD_DATA_RE = /^data:image\/(gif|png|jpeg|webp);/;
      function validateLink(url) {
        const str = url.trim().toLowerCase();
        return BAD_PROTO_RE.test(str) ? GOOD_DATA_RE.test(str) : true;
      }
      var RECODE_HOSTNAME_FOR = [
        "http:",
        "https:",
        "mailto:"
      ];
      function normalizeLink(url) {
        const parsed = mdurl.parse(url, true);
        if (parsed.hostname) {
          if (!parsed.protocol || RECODE_HOSTNAME_FOR.indexOf(parsed.protocol) >= 0) try {
            parsed.hostname = punycode_js.default.toASCII(parsed.hostname);
          } catch (er) {
          }
        }
        return mdurl.encode(mdurl.format(parsed));
      }
      function normalizeLinkText(url) {
        const parsed = mdurl.parse(url, true);
        if (parsed.hostname) {
          if (!parsed.protocol || RECODE_HOSTNAME_FOR.indexOf(parsed.protocol) >= 0) try {
            parsed.hostname = punycode_js.default.toUnicode(parsed.hostname);
          } catch (er) {
          }
        }
        return mdurl.decode(mdurl.format(parsed), mdurl.decode.defaultChars + "%");
      }
      function MarkdownIt(presetName, options) {
        if (!(this instanceof MarkdownIt)) return new MarkdownIt(presetName, options);
        if (!options) {
          if (!isString(presetName)) {
            options = presetName || {};
            presetName = "default";
          }
        }
        this.inline = new ParserInline();
        this.block = new ParserBlock();
        this.core = new Core();
        this.renderer = new Renderer();
        this.linkify = new linkify_it.default();
        this.validateLink = validateLink;
        this.normalizeLink = normalizeLink;
        this.normalizeLinkText = normalizeLinkText;
        this.utils = utils_exports;
        this.helpers = assign({}, helpers_exports);
        this.options = {};
        this.configure(presetName);
        if (options) this.set(options);
      }
      MarkdownIt.prototype.set = function(options) {
        assign(this.options, options);
        return this;
      };
      MarkdownIt.prototype.configure = function(presets) {
        const self2 = this;
        if (isString(presets)) {
          const presetName = presets;
          presets = config[presetName];
          if (!presets) throw new Error('Wrong `markdown-it` preset "' + presetName + '", check name');
        }
        if (!presets) throw new Error("Wrong `markdown-it` preset, can't be empty");
        if (presets.options) self2.set(presets.options);
        if (presets.components) Object.keys(presets.components).forEach(function(name) {
          if (presets.components[name].rules) self2[name].ruler.enableOnly(presets.components[name].rules);
          if (presets.components[name].rules2) self2[name].ruler2.enableOnly(presets.components[name].rules2);
        });
        return this;
      };
      MarkdownIt.prototype.enable = function(list2, ignoreInvalid) {
        let result = [];
        if (!Array.isArray(list2)) list2 = [list2];
        [
          "core",
          "block",
          "inline"
        ].forEach(function(chain) {
          result = result.concat(this[chain].ruler.enable(list2, true));
        }, this);
        result = result.concat(this.inline.ruler2.enable(list2, true));
        const missed = list2.filter(function(name) {
          return result.indexOf(name) < 0;
        });
        if (missed.length && !ignoreInvalid) throw new Error("MarkdownIt. Failed to enable unknown rule(s): " + missed);
        return this;
      };
      MarkdownIt.prototype.disable = function(list2, ignoreInvalid) {
        let result = [];
        if (!Array.isArray(list2)) list2 = [list2];
        [
          "core",
          "block",
          "inline"
        ].forEach(function(chain) {
          result = result.concat(this[chain].ruler.disable(list2, true));
        }, this);
        result = result.concat(this.inline.ruler2.disable(list2, true));
        const missed = list2.filter(function(name) {
          return result.indexOf(name) < 0;
        });
        if (missed.length && !ignoreInvalid) throw new Error("MarkdownIt. Failed to disable unknown rule(s): " + missed);
        return this;
      };
      MarkdownIt.prototype.use = function(plugin) {
        const args = [this].concat(Array.prototype.slice.call(arguments, 1));
        plugin.apply(plugin, args);
        return this;
      };
      MarkdownIt.prototype.parse = function(src, env) {
        if (typeof src !== "string") throw new Error("Input data should be a String");
        const state = new this.core.State(src, this, env);
        this.core.process(state);
        return state.tokens;
      };
      MarkdownIt.prototype.render = function(src, env) {
        env = env || {};
        return this.renderer.render(this.parse(src, env), this.options, env);
      };
      MarkdownIt.prototype.parseInline = function(src, env) {
        const state = new this.core.State(src, this, env);
        state.inlineMode = true;
        this.core.process(state);
        return state.tokens;
      };
      MarkdownIt.prototype.renderInline = function(src, env) {
        env = env || {};
        return this.renderer.render(this.parseInline(src, env), this.options, env);
      };
      module.exports = MarkdownIt;
    }
  });

  // node_modules/@marp-team/marpit/lib/helpers/wrap_array.js
  var require_wrap_array = __commonJS({
    "node_modules/@marp-team/marpit/lib/helpers/wrap_array.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.wrapArray = exports.default = void 0;
      var wrapArray = (valOrArr) => {
        if (valOrArr == null || valOrArr === false) return [];
        if (valOrArr instanceof Array) return valOrArr;
        return [valOrArr];
      };
      exports.wrapArray = wrapArray;
      var _default = exports.default = wrapArray;
    }
  });

  // node_modules/@marp-team/marpit/lib/plugin.js
  var require_plugin = __commonJS({
    "node_modules/@marp-team/marpit/lib/plugin.js"(exports, module) {
      "use strict";
      function marpitPlugin(plugin) {
        return function(md, ...args) {
          if (md.marpit) return plugin.call(this, md, ...args);
          throw new Error("Marpit plugin has detected incompatible markdown-it instance.");
        };
      }
      Object.defineProperty(marpitPlugin, "__esModule", {
        value: true
      });
      Object.defineProperty(marpitPlugin, "default", {
        value: marpitPlugin
      });
      Object.defineProperty(marpitPlugin, "marpitPlugin", {
        value: marpitPlugin
      });
      module.exports = marpitPlugin;
    }
  });

  // node_modules/picocolors/picocolors.browser.js
  var require_picocolors_browser = __commonJS({
    "node_modules/picocolors/picocolors.browser.js"(exports, module) {
      var x = String;
      var create = function() {
        return { isColorSupported: false, reset: x, bold: x, dim: x, italic: x, underline: x, inverse: x, hidden: x, strikethrough: x, black: x, red: x, green: x, yellow: x, blue: x, magenta: x, cyan: x, white: x, gray: x, bgBlack: x, bgRed: x, bgGreen: x, bgYellow: x, bgBlue: x, bgMagenta: x, bgCyan: x, bgWhite: x, blackBright: x, redBright: x, greenBright: x, yellowBright: x, blueBright: x, magentaBright: x, cyanBright: x, whiteBright: x, bgBlackBright: x, bgRedBright: x, bgGreenBright: x, bgYellowBright: x, bgBlueBright: x, bgMagentaBright: x, bgCyanBright: x, bgWhiteBright: x };
      };
      module.exports = create();
      module.exports.createColors = create;
    }
  });

  // (disabled):node_modules/postcss/lib/terminal-highlight
  var require_terminal_highlight = __commonJS({
    "(disabled):node_modules/postcss/lib/terminal-highlight"() {
    }
  });

  // node_modules/postcss/lib/css-syntax-error.js
  var require_css_syntax_error = __commonJS({
    "node_modules/postcss/lib/css-syntax-error.js"(exports, module) {
      "use strict";
      var pico = require_picocolors_browser();
      var terminalHighlight = require_terminal_highlight();
      var CssSyntaxError = class _CssSyntaxError extends Error {
        constructor(message, line, column, source, file, plugin) {
          super(message);
          this.name = "CssSyntaxError";
          this.reason = message;
          if (file) {
            this.file = file;
          }
          if (source) {
            this.source = source;
          }
          if (plugin) {
            this.plugin = plugin;
          }
          if (typeof line !== "undefined" && typeof column !== "undefined") {
            if (typeof line === "number") {
              this.line = line;
              this.column = column;
            } else {
              this.line = line.line;
              this.column = line.column;
              this.endLine = column.line;
              this.endColumn = column.column;
            }
          }
          this.setMessage();
          if (Error.captureStackTrace) {
            Error.captureStackTrace(this, _CssSyntaxError);
          }
        }
        setMessage() {
          this.message = this.plugin ? this.plugin + ": " : "";
          this.message += this.file ? this.file : "<css input>";
          if (typeof this.line !== "undefined") {
            this.message += ":" + this.line + ":" + this.column;
          }
          this.message += ": " + this.reason;
        }
        showSourceCode(color) {
          if (!this.source) return "";
          let css = this.source;
          if (color == null) color = pico.isColorSupported;
          let aside = (text) => text;
          let mark = (text) => text;
          let highlight = (text) => text;
          if (color) {
            let { bold, gray, red } = pico.createColors(true);
            mark = (text) => bold(red(text));
            aside = (text) => gray(text);
            if (terminalHighlight) {
              highlight = (text) => terminalHighlight(text);
            }
          }
          let lines = css.split(/\r?\n/);
          let start = Math.max(this.line - 3, 0);
          let end = Math.min(this.line + 2, lines.length);
          let maxWidth = String(end).length;
          return lines.slice(start, end).map((line, index) => {
            let number = start + 1 + index;
            let gutter = " " + (" " + number).slice(-maxWidth) + " | ";
            if (number === this.line) {
              if (line.length > 160) {
                let padding = 20;
                let endColumn = typeof this.endColumn === "number" ? this.endColumn : this.column;
                let subLineStart = Math.max(0, this.column - padding);
                let subLineEnd = Math.max(this.column + padding, endColumn + padding);
                let subLine = line.slice(subLineStart, subLineEnd);
                let spacing2 = aside(gutter.replace(/\d/g, " ")) + line.slice(subLineStart, this.column - 1).replace(/[^\t]/g, " ");
                return mark(">") + aside(gutter) + highlight(subLine) + "\n " + spacing2 + mark("^");
              }
              let spacing = aside(gutter.replace(/\d/g, " ")) + line.slice(0, this.column - 1).replace(/[^\t]/g, " ");
              return mark(">") + aside(gutter) + highlight(line) + "\n " + spacing + mark("^");
            }
            return " " + aside(gutter) + highlight(line);
          }).join("\n");
        }
        toString() {
          let code = this.showSourceCode();
          if (code) {
            code = "\n\n" + code + "\n";
          }
          return this.name + ": " + this.message + code;
        }
      };
      module.exports = CssSyntaxError;
      CssSyntaxError.default = CssSyntaxError;
    }
  });

  // node_modules/postcss/lib/stringifier.js
  var require_stringifier = __commonJS({
    "node_modules/postcss/lib/stringifier.js"(exports, module) {
      "use strict";
      var AT_NAME_END = /[\t\n\f\r "#'()/;[\\\]{}]/;
      var DEFAULT_RAW = {
        after: "\n",
        beforeClose: "\n",
        beforeComment: "\n",
        beforeDecl: "\n",
        beforeOpen: " ",
        beforeRule: "\n",
        colon: ": ",
        commentLeft: " ",
        commentRight: " ",
        emptyBody: "",
        indent: "    ",
        semicolon: false
      };
      function capitalize(str) {
        return str[0].toUpperCase() + str.slice(1);
      }
      function atruleStart(str, node) {
        let name = "@" + node.name;
        let params = node.params ? str.rawValue(node, "params") : "";
        let afterName = node.raws.afterName;
        if (typeof afterName === "undefined") {
          afterName = params ? " " : "";
        } else if (afterName === "" && params && !AT_NAME_END.test(params[0])) {
          afterName = " ";
        }
        return name + afterName + params;
      }
      function isCustomProperty(node) {
        if (!node.prop.startsWith("--")) return false;
        let before = node.raws.before;
        return typeof before === "undefined" || !/[^\s;]$/.test(before);
      }
      function pushBody(str, stack, node) {
        let nodes = node.nodes;
        let last = nodes.length - 1;
        while (last > 0) {
          if (nodes[last].type !== "comment") break;
          last -= 1;
        }
        let semicolon = str.raw(node, "semicolon");
        let isDocument = node.type === "document";
        for (let i = nodes.length - 1; i >= 0; i--) {
          let child = nodes[i];
          let childSemicolon = last !== i || semicolon;
          if (!childSemicolon && i < nodes.length - 1 && (child.type === "atrule" && !child.nodes || child.type === "decl" && isCustomProperty(child))) {
            childSemicolon = true;
          }
          stack.push({
            document: isDocument,
            node: child,
            semicolon: childSemicolon
          });
        }
      }
      function pushBlock(str, stack, node, start) {
        let between = str.raw(node, "between", "beforeOpen");
        str.builder(start + between + "{", node, "start");
        let hasNodes = node.nodes && node.nodes.length;
        let close = () => {
          let after = hasNodes ? str.raw(node, "after") : str.raw(node, "after", "emptyBody");
          if (after) str.builder(after);
          str.builder("}", node, "end");
          if (node.type === "rule" && node.raws.ownSemicolon) {
            str.builder(node.raws.ownSemicolon, node, "end");
          }
        };
        if (hasNodes) {
          stack.push(close);
          pushBody(str, stack, node);
        } else {
          close();
        }
      }
      var Stringifier = class _Stringifier {
        constructor(builder) {
          this.builder = builder;
        }
        atrule(node, semicolon) {
          let start = atruleStart(this, node);
          if (node.nodes) {
            this.block(node, start);
          } else {
            let end = (node.raws.between || "") + (semicolon ? ";" : "");
            this.builder(start + end, node);
          }
        }
        beforeAfter(node, detect) {
          let value;
          if (node.type === "decl") {
            value = this.raw(node, null, "beforeDecl");
          } else if (node.type === "comment") {
            value = this.raw(node, null, "beforeComment");
          } else if (detect === "before") {
            value = this.raw(node, null, "beforeRule");
          } else {
            value = this.raw(node, null, "beforeClose");
          }
          let buf = node.parent;
          let depth = 0;
          while (buf && buf.type !== "root") {
            depth += 1;
            buf = buf.parent;
          }
          if (value.includes("\n")) {
            let indent = this.raw(node, null, "indent");
            if (indent.length) {
              for (let step = 0; step < depth; step++) value += indent;
            }
          }
          return value;
        }
        block(node, start) {
          let between = this.raw(node, "between", "beforeOpen");
          this.builder(start + between + "{", node, "start");
          let after;
          if (node.nodes && node.nodes.length) {
            this.body(node);
            after = this.raw(node, "after");
          } else {
            after = this.raw(node, "after", "emptyBody");
          }
          if (after) this.builder(after);
          this.builder("}", node, "end");
        }
        body(node) {
          let proto = _Stringifier.prototype;
          let expandable = ["atrule", "block", "body", "rule", "stringify"].every(
            (method) => this[method] === proto[method]
          );
          let stack = [];
          pushBody(this, stack, node);
          while (stack.length > 0) {
            let entry = stack.pop();
            if (typeof entry === "function") {
              entry();
              continue;
            }
            let child = entry.node;
            let before = this.raw(child, "before");
            if (before) {
              this.builder(before);
            }
            if (expandable && child.type === "rule") {
              pushBlock(this, stack, child, this.rawValue(child, "selector"));
            } else if (expandable && child.type === "atrule" && child.nodes) {
              pushBlock(this, stack, child, atruleStart(this, child));
            } else {
              this.stringify(child, entry.semicolon);
            }
          }
        }
        comment(node) {
          let left = this.raw(node, "left", "commentLeft");
          let right = this.raw(node, "right", "commentRight");
          this.builder("/*" + left + node.text + right + "*/", node);
        }
        decl(node, semicolon) {
          let raws = node.raws;
          let between = this.raw(node, "between", "colon");
          let string = node.prop + between + this.rawValue(node, "value");
          if (node.important) {
            string += raws.important || " !important";
          }
          if (semicolon) string += ";";
          this.builder(string, node);
        }
        document(node) {
          this.body(node);
        }
        raw(node, own, detect) {
          let value;
          if (!detect) detect = own;
          if (own) {
            value = node.raws[own];
            if (typeof value !== "undefined") return value;
          }
          let parent = node.parent;
          if (detect === "before") {
            if (!parent || parent.type === "root" && parent.first === node) {
              return "";
            }
            if (parent && parent.type === "document") {
              return "";
            }
          }
          if (!parent) return DEFAULT_RAW[detect];
          let root = node.root();
          let cache = root.rawCache || (root.rawCache = {});
          if (typeof cache[detect] !== "undefined") {
            return cache[detect];
          }
          if (detect === "before" || detect === "after") {
            return this.beforeAfter(node, detect);
          } else {
            let method = "raw" + capitalize(detect);
            if (this[method]) {
              value = this[method](root, node);
            } else {
              root.walk((i) => {
                value = i.raws[own];
                if (typeof value !== "undefined") return false;
              });
            }
          }
          if (typeof value === "undefined") value = DEFAULT_RAW[detect];
          cache[detect] = value;
          return value;
        }
        rawBeforeClose(root) {
          let value;
          root.walk((i) => {
            if (i.nodes && i.nodes.length > 0) {
              if (typeof i.raws.after !== "undefined") {
                value = i.raws.after;
                if (value.includes("\n")) {
                  value = value.replace(/[^\n]+$/, "");
                }
                return false;
              }
            }
          });
          if (value) value = value.replace(/\S/g, "");
          return value;
        }
        rawBeforeComment(root, node) {
          let value;
          root.walkComments((i) => {
            if (typeof i.raws.before !== "undefined") {
              value = i.raws.before;
              if (value.includes("\n")) {
                value = value.replace(/[^\n]+$/, "");
              }
              return false;
            }
          });
          if (typeof value === "undefined") {
            value = this.raw(node, null, "beforeDecl");
          } else if (value) {
            value = value.replace(/\S/g, "");
          }
          return value;
        }
        rawBeforeDecl(root, node) {
          let value;
          root.walkDecls((i) => {
            if (typeof i.raws.before !== "undefined") {
              value = i.raws.before;
              if (value.includes("\n")) {
                value = value.replace(/[^\n]+$/, "");
              }
              return false;
            }
          });
          if (typeof value === "undefined") {
            value = this.raw(node, null, "beforeRule");
          } else if (value) {
            value = value.replace(/\S/g, "");
          }
          return value;
        }
        rawBeforeOpen(root) {
          let value;
          root.walk((i) => {
            if (i.type !== "decl") {
              value = i.raws.between;
              if (typeof value !== "undefined") return false;
            }
          });
          return value;
        }
        rawBeforeRule(root) {
          let value;
          root.walk((i) => {
            if (i.nodes && (i.parent !== root || root.first !== i)) {
              if (typeof i.raws.before !== "undefined") {
                value = i.raws.before;
                if (value.includes("\n")) {
                  value = value.replace(/[^\n]+$/, "");
                }
                return false;
              }
            }
          });
          if (value) value = value.replace(/\S/g, "");
          return value;
        }
        rawColon(root) {
          let value;
          root.walkDecls((i) => {
            if (typeof i.raws.between !== "undefined") {
              value = i.raws.between.replace(/[^\s:]/g, "");
              return false;
            }
          });
          return value;
        }
        rawEmptyBody(root) {
          let value;
          root.walk((i) => {
            if (i.nodes && i.nodes.length === 0) {
              value = i.raws.after;
              if (typeof value !== "undefined") return false;
            }
          });
          return value;
        }
        rawIndent(root) {
          if (root.raws.indent) return root.raws.indent;
          let value;
          root.walk((i) => {
            let p = i.parent;
            if (p && p !== root && p.parent && p.parent === root) {
              if (typeof i.raws.before !== "undefined") {
                let parts = i.raws.before.split("\n");
                value = parts[parts.length - 1];
                value = value.replace(/\S/g, "");
                return false;
              }
            }
          });
          return value;
        }
        rawSemicolon(root) {
          let value;
          root.walk((i) => {
            if (i.nodes && i.nodes.length && i.last.type === "decl") {
              value = i.raws.semicolon;
              if (typeof value !== "undefined") return false;
            }
          });
          return value;
        }
        rawValue(node, prop) {
          let value = node[prop];
          let raw = node.raws[prop];
          if (raw && raw.value === value) {
            return raw.raw;
          }
          return value;
        }
        root(node) {
          let inDocument = node.parent && node.parent.type === "document";
          if (!inDocument && node.source && node.source.input.hasBOM) {
            this.builder("\uFEFF", node, "start");
          }
          this.body(node);
          if (node.raws.after) {
            this.builder(node.raws.after);
          }
        }
        rule(node) {
          this.block(node, this.rawValue(node, "selector"));
          if (node.raws.ownSemicolon) {
            this.builder(node.raws.ownSemicolon, node, "end");
          }
        }
        stringify(node, semicolon) {
          if (!this[node.type]) {
            throw new Error(
              "Unknown AST node type " + node.type + ". Maybe you need to change PostCSS stringifier."
            );
          }
          this[node.type](node, semicolon);
        }
      };
      module.exports = Stringifier;
      Stringifier.default = Stringifier;
    }
  });

  // node_modules/postcss/lib/stringify.js
  var require_stringify = __commonJS({
    "node_modules/postcss/lib/stringify.js"(exports, module) {
      "use strict";
      var Stringifier = require_stringifier();
      var STYLE_TAG = /(<)(\/?style\b)/gi;
      var COMMENT_OPEN = /(<)(!--)/g;
      function escapeHTMLInCSS(str) {
        if (!str.includes("<")) return str;
        return str.replace(STYLE_TAG, "\\3c $2").replace(COMMENT_OPEN, "\\3c $2");
      }
      function cutEscaped(chunks, css, escaped) {
        let parts = [];
        let at = 0;
        let into = 0;
        for (let i = 0; i < chunks.length; i += 3) {
          let from = into;
          let end = at + chunks[i].length;
          while (at < end) {
            if (css[at] === escaped[into]) {
              at += 1;
              into += 1;
            } else {
              at += 1;
              into += 4;
            }
          }
          parts.push(escaped.slice(from, into));
        }
        return parts;
      }
      var SafeStringifier = class extends Stringifier {
        escapeHTML(print) {
          let builder = this.builder;
          let chunks, css;
          this.builder = (str, child, type) => {
            if (chunks) {
              css += str;
              chunks.push(str, child, type);
            } else if (str.includes("<")) {
              css = str;
              chunks = [str, child, type];
            } else {
              builder(str, child, type);
            }
          };
          print();
          this.builder = builder;
          if (!chunks) return;
          let escaped = escapeHTMLInCSS(css);
          if (escaped === css) {
            for (let i = 0; i < chunks.length; i += 3) {
              builder(chunks[i], chunks[i + 1], chunks[i + 2]);
            }
          } else {
            let parts = cutEscaped(chunks, css, escaped);
            for (let i = 0; i < chunks.length; i += 3) {
              builder(parts[i / 3], chunks[i + 1], chunks[i + 2]);
            }
          }
        }
        root(node) {
          if (node.parent && node.parent.type === "document") {
            this.escapeHTML(() => this.body(node));
            if (node.raws.after) this.builder(node.raws.after);
          } else {
            this.escapeHTML(() => super.root(node));
          }
        }
      };
      function stringify(node, builder) {
        let str = new SafeStringifier(builder);
        if (node.type === "root" || node.type === "document") {
          str.stringify(node);
        } else {
          str.escapeHTML(() => str.stringify(node));
        }
      }
      module.exports = stringify;
      stringify.default = stringify;
      stringify.escapeHTML = escapeHTMLInCSS;
    }
  });

  // node_modules/postcss/lib/symbols.js
  var require_symbols = __commonJS({
    "node_modules/postcss/lib/symbols.js"(exports, module) {
      "use strict";
      module.exports.isClean = /* @__PURE__ */ Symbol("isClean");
      module.exports.my = /* @__PURE__ */ Symbol("my");
    }
  });

  // node_modules/postcss/lib/node.js
  var require_node = __commonJS({
    "node_modules/postcss/lib/node.js"(exports, module) {
      "use strict";
      var CssSyntaxError = require_css_syntax_error();
      var Stringifier = require_stringifier();
      var stringify = require_stringify();
      var { isClean, my } = require_symbols();
      function cloneNode(obj, parent) {
        let cloned = new obj.constructor();
        let stack = [[obj, cloned, parent]];
        while (stack.length > 0) {
          let [source, target, targetParent] = stack.pop();
          for (let i in source) {
            if (!Object.prototype.hasOwnProperty.call(source, i)) {
              continue;
            }
            if (i === "proxyCache") continue;
            let value = source[i];
            let type = typeof value;
            if (i === "parent" && type === "object") {
              if (targetParent) target[i] = targetParent;
            } else if (i === "source") {
              target[i] = value;
            } else if (Array.isArray(value)) {
              let children = [];
              target[i] = children;
              for (let j of value) {
                let childClone = new j.constructor();
                children.push(childClone);
                stack.push([j, childClone, target]);
              }
            } else {
              if (type === "object" && value !== null) {
                let valueClone = new value.constructor();
                stack.push([value, valueClone, void 0]);
                value = valueClone;
              }
              target[i] = value;
            }
          }
        }
        return cloned;
      }
      function sourceOffset(inputCSS, position) {
        if (position && typeof position.offset !== "undefined") {
          return position.offset;
        }
        let column = 1;
        let line = 1;
        let offset = 0;
        for (let i = 0; i < inputCSS.length; i++) {
          if (line === position.line && column === position.column) {
            offset = i;
            break;
          }
          if (inputCSS[i] === "\n") {
            column = 1;
            line += 1;
          } else {
            column += 1;
          }
        }
        return offset;
      }
      var Node = class _Node {
        get proxyOf() {
          return this;
        }
        constructor(defaults = {}) {
          this.raws = {};
          this[isClean] = false;
          this[my] = true;
          for (let name of Object.keys(defaults)) {
            if (name === "__proto__") continue;
            if (name === "nodes") {
              this.nodes = [];
              for (let node of defaults[name]) {
                if (typeof node.clone === "function" && node.parent) {
                  this.append(node.clone());
                } else {
                  this.append(node);
                }
              }
            } else {
              this[name] = defaults[name];
            }
          }
        }
        addToError(error) {
          error.postcssNode = this;
          if (error.stack && this.source && /\n\s{4}at /.test(error.stack)) {
            let s = this.source;
            error.stack = error.stack.replace(
              /\n\s{4}at /,
              `$&${s.input.from}:${s.start.line}:${s.start.column}$&`
            );
          }
          return error;
        }
        after(add) {
          this.parent.insertAfter(this, add);
          return this;
        }
        assign(overrides = {}) {
          for (let name in overrides) {
            this[name] = overrides[name];
          }
          return this;
        }
        before(add) {
          this.parent.insertBefore(this, add);
          return this;
        }
        cleanRaws(keepBetween) {
          delete this.raws.before;
          delete this.raws.after;
          if (!keepBetween) delete this.raws.between;
        }
        clone(overrides = {}) {
          let cloned = cloneNode(this);
          for (let name in overrides) {
            cloned[name] = overrides[name];
          }
          return cloned;
        }
        cloneAfter(overrides = {}) {
          let cloned = this.clone(overrides);
          this.parent.insertAfter(this, cloned);
          return cloned;
        }
        cloneBefore(overrides = {}) {
          let cloned = this.clone(overrides);
          this.parent.insertBefore(this, cloned);
          return cloned;
        }
        error(message, opts = {}) {
          if (this.source) {
            let { end, start } = this.rangeBy(opts);
            return this.source.input.error(
              message,
              { column: start.column, line: start.line },
              { column: end.column, line: end.line },
              opts
            );
          }
          return new CssSyntaxError(message);
        }
        getProxyProcessor() {
          return {
            get(node, prop) {
              if (prop === "proxyOf") {
                return node;
              } else if (prop === "root") {
                return () => node.root().toProxy();
              } else {
                return node[prop];
              }
            },
            set(node, prop, value) {
              if (node[prop] === value) return true;
              node[prop] = value;
              if (prop === "prop" || prop === "value" || prop === "name" || prop === "params" || prop === "important" || /* c8 ignore next */
              prop === "text") {
                node.markDirty();
              }
              return true;
            }
          };
        }
        /* c8 ignore next 3 */
        markClean() {
          this[isClean] = true;
        }
        markDirty() {
          if (this[isClean]) {
            this[isClean] = false;
            let next = this;
            while (next = next.parent) {
              next[isClean] = false;
            }
          }
        }
        next() {
          if (!this.parent) return void 0;
          let index = this.parent.index(this);
          return this.parent.nodes[index + 1];
        }
        positionBy(opts = {}) {
          let inputString = "document" in this.source.input ? this.source.input.document : this.source.input.css;
          let pos = {
            column: this.source.start.column,
            line: this.source.start.line,
            offset: sourceOffset(inputString, this.source.start)
          };
          if (opts.index) {
            pos = this.positionInside(opts.index);
          } else if (opts.word) {
            let stringRepresentation = inputString.slice(
              sourceOffset(inputString, this.source.start),
              this.rangeBy().end.offset
            );
            let index = stringRepresentation.indexOf(opts.word);
            if (index !== -1) pos = this.positionInside(index);
          }
          return pos;
        }
        positionInside(index) {
          let column = this.source.start.column;
          let line = this.source.start.line;
          let inputString = "document" in this.source.input ? this.source.input.document : this.source.input.css;
          let offset = sourceOffset(inputString, this.source.start);
          let end = offset + index;
          for (let i = offset; i < end; i++) {
            if (inputString[i] === "\n") {
              column = 1;
              line += 1;
            } else {
              column += 1;
            }
          }
          return { column, line, offset: end };
        }
        prev() {
          if (!this.parent) return void 0;
          let index = this.parent.index(this);
          return this.parent.nodes[index - 1];
        }
        rangeBy(opts = {}) {
          let inputString = "document" in this.source.input ? this.source.input.document : this.source.input.css;
          let start = {
            column: this.source.start.column,
            line: this.source.start.line,
            offset: sourceOffset(inputString, this.source.start)
          };
          let end = this.source.end ? {
            column: this.source.end.column + 1,
            line: this.source.end.line,
            offset: typeof this.source.end.offset === "number" ? (
              // `source.end.offset` is exclusive, so we don't need to add 1
              this.source.end.offset
            ) : (
              // Since line/column in this.source.end is inclusive,
              // the `sourceOffset(... , this.source.end)` returns an inclusive offset.
              // So, we add 1 to convert it to exclusive.
              sourceOffset(inputString, this.source.end) + 1
            )
          } : {
            column: start.column + 1,
            line: start.line,
            offset: start.offset + 1
          };
          if (opts.word) {
            let stringRepresentation = inputString.slice(
              sourceOffset(inputString, this.source.start),
              end.offset
            );
            let index = stringRepresentation.indexOf(opts.word);
            if (index !== -1) {
              start = this.positionInside(index);
              end = this.positionInside(index + opts.word.length);
            }
          } else {
            if (opts.start) {
              start = {
                column: opts.start.column,
                line: opts.start.line,
                offset: sourceOffset(inputString, opts.start)
              };
            } else if (typeof opts.index === "number") {
              start = this.positionInside(opts.index);
            }
            if (opts.end) {
              end = {
                column: opts.end.column,
                line: opts.end.line,
                offset: sourceOffset(inputString, opts.end)
              };
            } else if (typeof opts.endIndex === "number") {
              end = this.positionInside(opts.endIndex);
            } else if (typeof opts.index === "number") {
              end = this.positionInside(opts.index + 1);
            }
          }
          if (end.line < start.line || end.line === start.line && end.column <= start.column) {
            end = {
              column: start.column + 1,
              line: start.line,
              offset: start.offset + 1
            };
          }
          return { end, start };
        }
        raw(prop, defaultType) {
          let str = new Stringifier();
          return str.raw(this, prop, defaultType);
        }
        remove() {
          if (this.parent) {
            this.parent.removeChild(this);
          }
          this.parent = void 0;
          return this;
        }
        replaceWith(...nodes) {
          if (this.parent) {
            let bookmark = this;
            let foundSelf = false;
            for (let node of nodes) {
              if (node === this) {
                foundSelf = true;
              } else if (foundSelf) {
                this.parent.insertAfter(bookmark, node);
                bookmark = node;
              } else {
                this.parent.insertBefore(bookmark, node);
              }
            }
            if (!foundSelf) {
              this.remove();
            }
          }
          return this;
        }
        root() {
          let result = this;
          while (result.parent && result.parent.type !== "document") {
            result = result.parent;
          }
          return result;
        }
        toJSON(_, inputs) {
          let emitInputs = inputs == null;
          inputs = inputs || /* @__PURE__ */ new Map();
          let holderOfRoot = [];
          let queue = [[this, holderOfRoot, 0]];
          for (let step = 0; step < queue.length; step++) {
            let [node, holder, key] = queue[step];
            let fixed2 = {};
            holder[key] = fixed2;
            for (let name in node) {
              if (!Object.prototype.hasOwnProperty.call(node, name)) {
                continue;
              }
              if (name === "parent" || name === "proxyCache") continue;
              let value = node[name];
              if (Array.isArray(value)) {
                let fixedArray = [];
                fixed2[name] = fixedArray;
                for (let i = 0; i < value.length; i++) {
                  let item = value[i];
                  if (typeof item === "object" && item.toJSON) {
                    if (item.toJSON === _Node.prototype.toJSON) {
                      queue.push([item, fixedArray, i]);
                    } else {
                      fixedArray[i] = item.toJSON(null, inputs);
                    }
                  } else {
                    fixedArray[i] = item;
                  }
                }
              } else if (typeof value === "object" && value.toJSON) {
                if (value.toJSON === _Node.prototype.toJSON) {
                  queue.push([value, fixed2, name]);
                } else {
                  fixed2[name] = value.toJSON(null, inputs);
                }
              } else if (name === "source") {
                if (value == null) continue;
                let inputId = inputs.get(value.input);
                if (inputId == null) {
                  inputId = inputs.size;
                  inputs.set(value.input, inputId);
                }
                fixed2[name] = {
                  end: value.end,
                  inputId,
                  start: value.start
                };
              } else {
                fixed2[name] = value;
              }
            }
          }
          let fixed = holderOfRoot[0];
          if (emitInputs) {
            fixed.inputs = [...inputs.keys()].map((input) => input.toJSON());
          }
          return fixed;
        }
        toProxy() {
          if (!this.proxyCache) {
            this.proxyCache = new Proxy(this, this.getProxyProcessor());
          }
          return this.proxyCache;
        }
        toString(stringifier = stringify) {
          if (stringifier.stringify) stringifier = stringifier.stringify;
          let result = "";
          stringifier(this, (i) => {
            result += i;
          });
          return result;
        }
        warn(result, text, opts = {}) {
          let data = { node: this };
          for (let i in opts) data[i] = opts[i];
          return result.warn(text, data);
        }
      };
      module.exports = Node;
      Node.default = Node;
    }
  });

  // node_modules/postcss/lib/comment.js
  var require_comment = __commonJS({
    "node_modules/postcss/lib/comment.js"(exports, module) {
      "use strict";
      var Node = require_node();
      var Comment = class extends Node {
        constructor(defaults) {
          super(defaults);
          this.type = "comment";
        }
      };
      module.exports = Comment;
      Comment.default = Comment;
    }
  });

  // node_modules/postcss/lib/declaration.js
  var require_declaration = __commonJS({
    "node_modules/postcss/lib/declaration.js"(exports, module) {
      "use strict";
      var Node = require_node();
      var Declaration = class extends Node {
        get variable() {
          return this.prop.startsWith("--") || this.prop[0] === "$";
        }
        constructor(defaults) {
          if (defaults && typeof defaults.value !== "undefined" && typeof defaults.value !== "string") {
            defaults = { ...defaults, value: String(defaults.value) };
          }
          super(defaults);
          this.type = "decl";
        }
      };
      module.exports = Declaration;
      Declaration.default = Declaration;
    }
  });

  // node_modules/postcss/lib/container.js
  var require_container = __commonJS({
    "node_modules/postcss/lib/container.js"(exports, module) {
      "use strict";
      var Comment = require_comment();
      var Declaration = require_declaration();
      var Node = require_node();
      var { isClean, my } = require_symbols();
      var AtRule;
      var parse;
      var Root;
      var Rule;
      function cleanSource(nodes) {
        let stack = nodes.slice();
        while (stack.length > 0) {
          let node = stack.pop();
          delete node.source;
          if (node.nodes) {
            node.nodes = node.nodes.slice();
            for (let i of node.nodes) stack.push(i);
          }
        }
        return nodes.slice();
      }
      function markTreeDirty(node) {
        let stack = [node];
        while (stack.length > 0) {
          let next = stack.pop();
          next[isClean] = false;
          if (next.proxyOf.nodes) {
            for (let i of next.proxyOf.nodes) stack.push(i);
          }
        }
      }
      var Container = class _Container extends Node {
        get first() {
          if (!this.proxyOf.nodes) return void 0;
          return this.proxyOf.nodes[0];
        }
        get last() {
          if (!this.proxyOf.nodes) return void 0;
          return this.proxyOf.nodes[this.proxyOf.nodes.length - 1];
        }
        append(...children) {
          for (let child of children) {
            let nodes = this.normalize(child, this.last);
            for (let node of nodes) this.proxyOf.nodes.push(node);
          }
          this.markDirty();
          return this;
        }
        cleanRaws(keepBetween) {
          let stack = [this];
          while (stack.length > 0) {
            let node = stack.pop();
            if (node !== this && node.cleanRaws !== _Container.prototype.cleanRaws) {
              node.cleanRaws(keepBetween);
              continue;
            }
            Node.prototype.cleanRaws.call(node, keepBetween);
            if (node.nodes) {
              for (let child of node.nodes) stack.push(child);
            }
          }
        }
        each(callback) {
          if (!this.proxyOf.nodes) return void 0;
          let iterator = this.getIterator();
          let index, result;
          while (this.indexes[iterator] < this.proxyOf.nodes.length) {
            index = this.indexes[iterator];
            result = callback(this.proxyOf.nodes[index], index);
            if (result === false) break;
            this.indexes[iterator] += 1;
          }
          delete this.indexes[iterator];
          return result;
        }
        every(condition) {
          return this.nodes.every(condition);
        }
        getIterator() {
          if (!this.lastEach) this.lastEach = 0;
          if (!this.indexes) this.indexes = {};
          this.lastEach += 1;
          let iterator = this.lastEach;
          this.indexes[iterator] = 0;
          return iterator;
        }
        getProxyProcessor() {
          return {
            get(node, prop) {
              if (prop === "proxyOf") {
                return node;
              } else if (!node[prop]) {
                return node[prop];
              } else if (prop === "each" || typeof prop === "string" && prop.startsWith("walk")) {
                return (...args) => {
                  return node[prop](
                    ...args.map((i) => {
                      if (typeof i === "function") {
                        return (child, index) => i(child.toProxy(), index);
                      } else {
                        return i;
                      }
                    })
                  );
                };
              } else if (prop === "every" || prop === "some") {
                return (cb) => {
                  return node[prop](
                    (child, ...other) => cb(child.toProxy(), ...other)
                  );
                };
              } else if (prop === "root") {
                return () => node.root().toProxy();
              } else if (prop === "nodes") {
                return node.nodes.map((i) => i.toProxy());
              } else if (prop === "first" || prop === "last") {
                return node[prop].toProxy();
              } else {
                return node[prop];
              }
            },
            set(node, prop, value) {
              if (node[prop] === value) return true;
              node[prop] = value;
              if (prop === "name" || prop === "params" || prop === "selector") {
                node.markDirty();
              }
              return true;
            }
          };
        }
        index(child) {
          if (typeof child === "number") return child;
          if (child.proxyOf) child = child.proxyOf;
          return this.proxyOf.nodes.indexOf(child);
        }
        insertAfter(exist, add) {
          let existIndex = this.index(exist);
          let nodes = this.normalize(add, this.proxyOf.nodes[existIndex]).reverse();
          existIndex = this.index(exist);
          for (let node of nodes) this.proxyOf.nodes.splice(existIndex + 1, 0, node);
          let index;
          for (let id in this.indexes) {
            index = this.indexes[id];
            if (existIndex < index) {
              this.indexes[id] = index + nodes.length;
            }
          }
          this.markDirty();
          return this;
        }
        insertBefore(exist, add) {
          let existIndex = this.index(exist);
          let type = existIndex === 0 ? "prepend" : false;
          let nodes = this.normalize(
            add,
            this.proxyOf.nodes[existIndex],
            type
          ).reverse();
          existIndex = this.index(exist);
          for (let node of nodes) this.proxyOf.nodes.splice(existIndex, 0, node);
          let index;
          for (let id in this.indexes) {
            index = this.indexes[id];
            if (existIndex <= index) {
              this.indexes[id] = index + nodes.length;
            }
          }
          this.markDirty();
          return this;
        }
        normalize(nodes, sample) {
          if (typeof nodes === "string") {
            nodes = cleanSource(parse(nodes).nodes);
          } else if (typeof nodes === "undefined") {
            nodes = [];
          } else if (Array.isArray(nodes)) {
            nodes = nodes.slice(0);
            for (let i of nodes) {
              if (i.parent) i.parent.removeChild(i, "ignore");
            }
          } else if (nodes.type === "root" && this.type !== "document") {
            nodes = nodes.nodes.slice(0);
            for (let i of nodes) {
              if (i.parent) i.parent.removeChild(i, "ignore");
            }
          } else if (nodes.type) {
            nodes = [nodes];
          } else if (nodes.prop) {
            if (typeof nodes.value === "undefined") {
              throw new Error("Value field is missed in node creation");
            } else if (typeof nodes.value !== "string") {
              nodes.value = String(nodes.value);
            }
            nodes = [new Declaration(nodes)];
          } else if (nodes.selector || nodes.selectors) {
            nodes = [new Rule(nodes)];
          } else if (nodes.name) {
            nodes = [new AtRule(nodes)];
          } else if (nodes.text) {
            nodes = [new Comment(nodes)];
          } else {
            throw new Error("Unknown node type in node creation");
          }
          let processed = nodes.map((i) => {
            if (!i[my]) _Container.rebuild(i);
            i = i.proxyOf;
            if (i.parent) i.parent.removeChild(i);
            if (i[isClean]) markTreeDirty(i);
            if (!i.raws) i.raws = {};
            if (typeof i.raws.before === "undefined") {
              if (sample && typeof sample.raws.before !== "undefined") {
                i.raws.before = sample.raws.before.replace(/\S/g, "");
              }
            }
            i.parent = this.proxyOf;
            return i;
          });
          return processed;
        }
        prepend(...children) {
          children = children.reverse();
          for (let child of children) {
            let nodes = this.normalize(child, this.first, "prepend").reverse();
            for (let node of nodes) this.proxyOf.nodes.unshift(node);
            for (let id in this.indexes) {
              this.indexes[id] = this.indexes[id] + nodes.length;
            }
          }
          this.markDirty();
          return this;
        }
        push(child) {
          child.parent = this;
          this.proxyOf.nodes.push(child);
          return this;
        }
        removeAll() {
          for (let node of this.proxyOf.nodes) node.parent = void 0;
          this.proxyOf.nodes = [];
          this.markDirty();
          return this;
        }
        removeChild(child) {
          child = this.index(child);
          this.proxyOf.nodes[child].parent = void 0;
          this.proxyOf.nodes.splice(child, 1);
          let index;
          for (let id in this.indexes) {
            index = this.indexes[id];
            if (index >= child) {
              this.indexes[id] = index - 1;
            }
          }
          this.markDirty();
          return this;
        }
        replaceValues(pattern, opts, callback) {
          if (!callback) {
            callback = opts;
            opts = {};
          }
          this.walkDecls((decl) => {
            if (opts.props && !opts.props.includes(decl.prop)) return;
            if (opts.fast && !decl.value.includes(opts.fast)) return;
            decl.value = decl.value.replace(pattern, callback);
          });
          this.markDirty();
          return this;
        }
        some(condition) {
          return this.nodes.some(condition);
        }
        walk(callback) {
          if (!this.proxyOf.nodes) return void 0;
          let stack = [{ iterator: this.getIterator(), node: this.proxyOf }];
          while (stack.length > 0) {
            let { iterator, node } = stack[stack.length - 1];
            let index = node.indexes[iterator];
            if (index >= node.proxyOf.nodes.length) {
              delete node.indexes[iterator];
              stack.pop();
              let parent = stack[stack.length - 1];
              if (parent) parent.node.indexes[parent.iterator] += 1;
              continue;
            }
            let child = node.proxyOf.nodes[index];
            let result;
            try {
              result = callback(child, index);
            } catch (e) {
              throw child.addToError(e);
            }
            if (result === false) {
              for (let opened of stack) {
                delete opened.node.indexes[opened.iterator];
              }
              return false;
            }
            if (child.walk && child.proxyOf.nodes) {
              stack.push({ iterator: child.getIterator(), node: child });
            } else {
              node.indexes[iterator] += 1;
            }
          }
          return void 0;
        }
        walkAtRules(name, callback) {
          if (!callback) {
            callback = name;
            return this.walk((child, i) => {
              if (child.type === "atrule") {
                return callback(child, i);
              }
            });
          }
          if (name instanceof RegExp) {
            return this.walk((child, i) => {
              if (child.type === "atrule" && name.test(child.name)) {
                return callback(child, i);
              }
            });
          }
          return this.walk((child, i) => {
            if (child.type === "atrule" && child.name === name) {
              return callback(child, i);
            }
          });
        }
        walkComments(callback) {
          return this.walk((child, i) => {
            if (child.type === "comment") {
              return callback(child, i);
            }
          });
        }
        walkDecls(prop, callback) {
          if (!callback) {
            callback = prop;
            return this.walk((child, i) => {
              if (child.type === "decl") {
                return callback(child, i);
              }
            });
          }
          if (prop instanceof RegExp) {
            return this.walk((child, i) => {
              if (child.type === "decl" && prop.test(child.prop)) {
                return callback(child, i);
              }
            });
          }
          return this.walk((child, i) => {
            if (child.type === "decl" && child.prop === prop) {
              return callback(child, i);
            }
          });
        }
        walkRules(selector, callback) {
          if (!callback) {
            callback = selector;
            return this.walk((child, i) => {
              if (child.type === "rule") {
                return callback(child, i);
              }
            });
          }
          if (selector instanceof RegExp) {
            return this.walk((child, i) => {
              if (child.type === "rule" && selector.test(child.selector)) {
                return callback(child, i);
              }
            });
          }
          return this.walk((child, i) => {
            if (child.type === "rule" && child.selector === selector) {
              return callback(child, i);
            }
          });
        }
      };
      Container.registerParse = (dependant) => {
        parse = dependant;
      };
      Container.registerRule = (dependant) => {
        Rule = dependant;
      };
      Container.registerAtRule = (dependant) => {
        AtRule = dependant;
      };
      Container.registerRoot = (dependant) => {
        Root = dependant;
      };
      module.exports = Container;
      Container.default = Container;
      Container.rebuild = (node) => {
        let stack = [node];
        while (stack.length > 0) {
          let next = stack.pop();
          if (next.type === "atrule") {
            Object.setPrototypeOf(next, AtRule.prototype);
          } else if (next.type === "rule") {
            Object.setPrototypeOf(next, Rule.prototype);
          } else if (next.type === "decl") {
            Object.setPrototypeOf(next, Declaration.prototype);
          } else if (next.type === "comment") {
            Object.setPrototypeOf(next, Comment.prototype);
          } else if (next.type === "root") {
            Object.setPrototypeOf(next, Root.prototype);
          }
          next[my] = true;
          if (next.nodes) {
            for (let child of next.nodes) stack.push(child);
          }
        }
      };
    }
  });

  // node_modules/postcss/lib/at-rule.js
  var require_at_rule = __commonJS({
    "node_modules/postcss/lib/at-rule.js"(exports, module) {
      "use strict";
      var Container = require_container();
      var AtRule = class extends Container {
        constructor(defaults) {
          super(defaults);
          this.type = "atrule";
        }
        append(...children) {
          if (!this.proxyOf.nodes) this.nodes = [];
          return super.append(...children);
        }
        prepend(...children) {
          if (!this.proxyOf.nodes) this.nodes = [];
          return super.prepend(...children);
        }
      };
      module.exports = AtRule;
      AtRule.default = AtRule;
      Container.registerAtRule(AtRule);
    }
  });

  // node_modules/postcss/lib/document.js
  var require_document = __commonJS({
    "node_modules/postcss/lib/document.js"(exports, module) {
      "use strict";
      var Container = require_container();
      var LazyResult;
      var Processor;
      var Document = class extends Container {
        constructor(defaults) {
          super({ type: "document", ...defaults });
          if (!this.nodes) {
            this.nodes = [];
          }
        }
        toResult(opts = {}) {
          let lazy = new LazyResult(new Processor(), this, opts);
          return lazy.stringify();
        }
      };
      Document.registerLazyResult = (dependant) => {
        LazyResult = dependant;
      };
      Document.registerProcessor = (dependant) => {
        Processor = dependant;
      };
      module.exports = Document;
      Document.default = Document;
    }
  });

  // node_modules/nanoid/non-secure/index.cjs
  var require_non_secure = __commonJS({
    "node_modules/nanoid/non-secure/index.cjs"(exports, module) {
      var urlAlphabet = "useandom-26T198340PX75pxJACKVERYMINDBUSHWOLF_GQZbfghjklqvwyzrict";
      var customAlphabet = (alphabet, defaultSize = 21) => {
        return (size = defaultSize) => {
          let id = "";
          let i = size | 0;
          while (i-- > 0) {
            id += alphabet[Math.random() * alphabet.length | 0];
          }
          return id;
        };
      };
      var nanoid = (size = 21) => {
        let id = "";
        let i = size | 0;
        while (i-- > 0) {
          id += urlAlphabet[Math.random() * 64 | 0];
        }
        return id;
      };
      module.exports = { nanoid, customAlphabet };
    }
  });

  // (disabled):path
  var require_path = __commonJS({
    "(disabled):path"() {
    }
  });

  // (disabled):node_modules/source-map-js/source-map.js
  var require_source_map = __commonJS({
    "(disabled):node_modules/source-map-js/source-map.js"() {
    }
  });

  // (disabled):url
  var require_url = __commonJS({
    "(disabled):url"() {
    }
  });

  // (disabled):fs
  var require_fs = __commonJS({
    "(disabled):fs"() {
    }
  });

  // node_modules/postcss/lib/previous-map.js
  var require_previous_map = __commonJS({
    "node_modules/postcss/lib/previous-map.js"(exports, module) {
      "use strict";
      var { existsSync, readFileSync, realpathSync } = require_fs();
      var { dirname, isAbsolute, join, relative, sep } = require_path();
      var { SourceMapConsumer, SourceMapGenerator } = require_source_map();
      function realPath(path) {
        try {
          return realpathSync(path);
        } catch {
          return path;
        }
      }
      function fromBase64(str) {
        if (Buffer) {
          return Buffer.from(str, "base64").toString();
        } else {
          return window.atob(str);
        }
      }
      var PreviousMap = class {
        constructor(css, opts) {
          if (opts.map === false) return;
          if (opts.unsafeMap) this.unsafeMap = true;
          this.loadAnnotation(css);
          this.inline = this.startWith(this.annotation, "data:");
          let prev = opts.map ? opts.map.prev : void 0;
          let text = this.loadMap(opts.from, prev);
          if (!this.mapFile && opts.from) {
            this.mapFile = opts.from;
          }
          if (this.mapFile) this.root = dirname(this.mapFile);
          if (text) this.text = text;
        }
        consumer() {
          if (!this.consumerCache) {
            this.consumerCache = new SourceMapConsumer(this.json || this.text);
          }
          return this.consumerCache;
        }
        decodeInline(text) {
          let baseCharsetUri = /^data:application\/json;charset=utf-?8;base64,/i;
          let baseUri = /^data:application\/json;base64,/i;
          let charsetUri = /^data:application\/json;charset=utf-?8,/i;
          let uri = /^data:application\/json,/i;
          let uriMatch = text.match(charsetUri) || text.match(uri);
          if (uriMatch) {
            return decodeURIComponent(text.substr(uriMatch[0].length));
          }
          let baseUriMatch = text.match(baseCharsetUri) || text.match(baseUri);
          if (baseUriMatch) {
            return fromBase64(text.substr(baseUriMatch[0].length));
          }
          let encoding = text.slice("data:application/json;".length);
          encoding = encoding.slice(0, encoding.indexOf(","));
          throw new Error("Unsupported source map encoding " + encoding);
        }
        getAnnotationURL(sourceMapString) {
          return sourceMapString.replace(/^\/\*\s*# sourceMappingURL=/, "").trim();
        }
        isMap(map) {
          if (typeof map !== "object") return false;
          return typeof map.mappings === "string" || typeof map._mappings === "string" || Array.isArray(map.sections);
        }
        loadAnnotation(css) {
          let comments = css.match(/\/\*\s*# sourceMappingURL=/g);
          if (!comments) return;
          let start = css.lastIndexOf(comments.pop());
          let end = css.indexOf("*/", start);
          if (start > -1 && end > -1) {
            this.annotation = this.getAnnotationURL(css.substring(start, end));
          }
        }
        loadFile(path, cssFile, trusted) {
          if (!trusted && !this.unsafeMap) {
            if (!/\.map$/i.test(path)) return void 0;
            if (!cssFile) return void 0;
            let rel = relative(realPath(dirname(cssFile)), realPath(path));
            if (rel === ".." || rel.startsWith(".." + sep) || isAbsolute(rel)) {
              return void 0;
            }
          }
          this.root = dirname(path);
          if (existsSync(path)) {
            this.mapFile = path;
            return readFileSync(path, "utf-8").toString().trim();
          }
        }
        loadMap(file, prev) {
          if (prev === false) return false;
          if (prev) {
            if (typeof prev === "string") {
              return prev;
            } else if (typeof prev === "function") {
              let prevPath = prev(file);
              if (prevPath) {
                let map = this.loadFile(prevPath, file, true);
                if (!map) {
                  throw new Error(
                    "Unable to load previous source map: " + prevPath.toString()
                  );
                }
                return map;
              }
            } else if (prev instanceof SourceMapConsumer) {
              return SourceMapGenerator.fromSourceMap(prev).toString();
            } else if (prev instanceof SourceMapGenerator) {
              return prev.toString();
            } else if (this.isMap(prev)) {
              return JSON.stringify(prev);
            } else {
              throw new Error(
                "Unsupported previous source map format: " + prev.toString()
              );
            }
          } else if (this.inline) {
            return this.decodeInline(this.annotation);
          } else if (this.annotation) {
            let map = this.annotation;
            if (file) map = join(dirname(file), map);
            let unknown = this.loadFile(map, file, false);
            if (unknown) {
              try {
                this.json = JSON.parse(unknown.replace(/^\)]}'[^\n]*\n/, ""));
              } catch {
                return void 0;
              }
            }
            return unknown;
          }
        }
        startWith(string, start) {
          if (!string) return false;
          return string.substr(0, start.length) === start;
        }
        withContent() {
          return !!(this.consumer().sourcesContent && this.consumer().sourcesContent.length > 0);
        }
      };
      module.exports = PreviousMap;
      PreviousMap.default = PreviousMap;
    }
  });

  // node_modules/postcss/lib/input.js
  var require_input = __commonJS({
    "node_modules/postcss/lib/input.js"(exports, module) {
      "use strict";
      var { nanoid } = require_non_secure();
      var { isAbsolute, resolve } = require_path();
      var { SourceMapConsumer, SourceMapGenerator } = require_source_map();
      var { fileURLToPath, pathToFileURL } = require_url();
      var CssSyntaxError = require_css_syntax_error();
      var PreviousMap = require_previous_map();
      var terminalHighlight = require_terminal_highlight();
      var lineToIndexCache = /* @__PURE__ */ Symbol("lineToIndexCache");
      var sourceMapAvailable = Boolean(SourceMapConsumer && SourceMapGenerator);
      var pathAvailable = Boolean(resolve && isAbsolute);
      function getLineToIndex(input) {
        if (input[lineToIndexCache]) return input[lineToIndexCache];
        let lines = input.css.split("\n");
        let lineToIndex = new Array(lines.length);
        let prevIndex = 0;
        for (let i = 0, l = lines.length; i < l; i++) {
          lineToIndex[i] = prevIndex;
          prevIndex += lines[i].length + 1;
        }
        input[lineToIndexCache] = lineToIndex;
        return lineToIndex;
      }
      var Input = class {
        get from() {
          return this.file || this.id;
        }
        constructor(css, opts = {}) {
          if (css === null || typeof css === "undefined" || typeof css === "object" && !css.toString) {
            throw new Error(`PostCSS received ${css} instead of CSS string`);
          }
          this.css = css.toString();
          if (this.css[0] === "\uFEFF" || this.css[0] === "\uFFFE") {
            this.hasBOM = true;
            this.css = this.css.slice(1);
          } else {
            this.hasBOM = false;
          }
          this.document = this.css;
          if (opts.document) this.document = opts.document.toString();
          if (opts.from) {
            if (!pathAvailable || /^\w+:\/\//.test(opts.from) || isAbsolute(opts.from)) {
              this.file = opts.from;
            } else {
              this.file = resolve(opts.from);
            }
          }
          if (pathAvailable && sourceMapAvailable) {
            let map = new PreviousMap(this.css, opts);
            if (map.text) {
              this.map = map;
              let file = map.consumer().file;
              if (!this.file && file) this.file = this.mapResolve(file);
            }
          }
          if (!this.file) {
            this.id = "<input css " + nanoid(6) + ">";
          }
          if (this.map) this.map.file = this.from;
        }
        error(message, line, column, opts = {}) {
          let endColumn, endLine, endOffset, offset, result;
          if (line && typeof line === "object") {
            let start = line;
            let end = column;
            if (typeof start.offset === "number") {
              offset = start.offset;
              let pos = this.fromOffset(offset);
              line = pos.line;
              column = pos.col;
            } else {
              line = start.line;
              column = start.column;
              offset = this.fromLineAndColumn(line, column);
            }
            if (typeof end.offset === "number") {
              endOffset = end.offset;
              let pos = this.fromOffset(endOffset);
              endLine = pos.line;
              endColumn = pos.col;
            } else {
              endLine = end.line;
              endColumn = end.column;
              endOffset = this.fromLineAndColumn(end.line, end.column);
            }
          } else if (!column) {
            offset = line;
            let pos = this.fromOffset(offset);
            line = pos.line;
            column = pos.col;
          } else {
            offset = this.fromLineAndColumn(line, column);
          }
          let origin = this.origin(line, column, endLine, endColumn);
          if (origin) {
            result = new CssSyntaxError(
              message,
              origin.endLine === void 0 ? origin.line : { column: origin.column, line: origin.line },
              origin.endLine === void 0 ? origin.column : { column: origin.endColumn, line: origin.endLine },
              origin.source,
              origin.file,
              opts.plugin
            );
          } else {
            result = new CssSyntaxError(
              message,
              endLine === void 0 ? line : { column, line },
              endLine === void 0 ? column : { column: endColumn, line: endLine },
              this.css,
              this.file,
              opts.plugin
            );
          }
          result.input = {
            column,
            endColumn,
            endLine,
            endOffset,
            line,
            offset,
            source: this.css
          };
          if (this.file) {
            if (pathToFileURL) {
              result.input.url = pathToFileURL(this.file).toString();
            }
            result.input.file = this.file;
          }
          return result;
        }
        fromLineAndColumn(line, column) {
          let lineToIndex = getLineToIndex(this);
          let index = lineToIndex[line - 1];
          return index + column - 1;
        }
        fromOffset(offset) {
          let lineToIndex = getLineToIndex(this);
          let lastLine = lineToIndex[lineToIndex.length - 1];
          let min = 0;
          if (offset >= lastLine) {
            min = lineToIndex.length - 1;
          } else {
            let max = lineToIndex.length - 2;
            let mid;
            while (min < max) {
              mid = min + (max - min >> 1);
              if (offset < lineToIndex[mid]) {
                max = mid - 1;
              } else if (offset >= lineToIndex[mid + 1]) {
                min = mid + 1;
              } else {
                min = mid;
                break;
              }
            }
          }
          return {
            col: offset - lineToIndex[min] + 1,
            line: min + 1
          };
        }
        mapResolve(file) {
          if (/^\w+:\/\//.test(file)) {
            return file;
          }
          return resolve(this.map.consumer().sourceRoot || this.map.root || ".", file);
        }
        origin(line, column, endLine, endColumn) {
          if (!this.map) return false;
          let consumer = this.map.consumer();
          let from = consumer.originalPositionFor({ column: column - 1, line });
          if (!from.source) return false;
          let to;
          if (typeof endLine === "number") {
            let toPosition = consumer.originalPositionFor({
              column: endColumn - 1,
              line: endLine
            });
            if (toPosition.source) to = toPosition;
          }
          let fromUrl;
          if (isAbsolute(from.source)) {
            fromUrl = pathToFileURL(from.source);
          } else {
            fromUrl = new URL(
              from.source,
              pathToFileURL(this.map.mapFile || resolve(".") + "/")
            );
          }
          let result = {
            column: from.column + 1,
            endColumn: to && to.column + 1,
            endLine: to && to.line,
            line: from.line,
            url: fromUrl.toString()
          };
          if (fromUrl.protocol === "file:") {
            if (fileURLToPath) {
              result.file = fileURLToPath(fromUrl);
            } else {
              throw new Error(`file: protocol is not available in this PostCSS build`);
            }
          }
          let source = consumer.sourceContentFor(from.source);
          if (source) result.source = source;
          return result;
        }
        toJSON() {
          let json = {};
          for (let name of ["hasBOM", "css", "file", "id"]) {
            if (this[name] != null) {
              json[name] = this[name];
            }
          }
          if (this.map) {
            json.map = { ...this.map };
            if (json.map.consumerCache) {
              json.map.consumerCache = void 0;
            }
          }
          return json;
        }
      };
      module.exports = Input;
      Input.default = Input;
      if (terminalHighlight && terminalHighlight.registerInput) {
        terminalHighlight.registerInput(Input);
      }
    }
  });

  // node_modules/postcss/lib/root.js
  var require_root = __commonJS({
    "node_modules/postcss/lib/root.js"(exports, module) {
      "use strict";
      var Container = require_container();
      var LazyResult;
      var Processor;
      var Root = class extends Container {
        constructor(defaults) {
          super(defaults);
          this.type = "root";
          if (!this.nodes) this.nodes = [];
        }
        normalize(child, sample, type) {
          let keepBefore = /* @__PURE__ */ new Set();
          for (let node of Array.isArray(child) ? child : [child]) {
            if (node && typeof node === "object" && !node.parent && node.raws && typeof node.raws.before !== "undefined") {
              keepBefore.add(node.raws);
            }
          }
          let nodes = super.normalize(child);
          if (sample) {
            if (type === "prepend") {
              if (this.nodes.length > 1) {
                sample.raws.before = this.nodes[1].raws.before;
              } else {
                delete sample.raws.before;
              }
            } else if (this.first !== sample) {
              for (let node of nodes) {
                if (!keepBefore.has(node.raws)) {
                  node.raws.before = sample.raws.before;
                }
              }
            }
          }
          return nodes;
        }
        removeChild(child, ignore) {
          let index = this.index(child);
          if (!ignore && index === 0 && this.nodes.length > 1) {
            this.nodes[1].raws.before = this.nodes[index].raws.before;
          }
          return super.removeChild(child);
        }
        toResult(opts = {}) {
          let lazy = new LazyResult(new Processor(), this, opts);
          return lazy.stringify();
        }
      };
      Root.registerLazyResult = (dependant) => {
        LazyResult = dependant;
      };
      Root.registerProcessor = (dependant) => {
        Processor = dependant;
      };
      module.exports = Root;
      Root.default = Root;
      Container.registerRoot(Root);
    }
  });

  // node_modules/postcss/lib/list.js
  var require_list = __commonJS({
    "node_modules/postcss/lib/list.js"(exports, module) {
      "use strict";
      var list = {
        comma(string) {
          return list.split(string, [","], true);
        },
        space(string) {
          let spaces = [" ", "\n", "	", "\r", "\f"];
          return list.split(string, spaces);
        },
        split(string, separators, last) {
          if (typeof string !== "string") return [];
          let array = [];
          let current = "";
          let split = false;
          let func = 0;
          let inQuote = false;
          let prevQuote = "";
          let escape = false;
          let inComment = false;
          for (let i = 0; i < string.length; i++) {
            let letter = string[i];
            if (inComment) {
              current += letter;
              if (letter === "*" && string[i + 1] === "/") {
                current += "/";
                i += 1;
                inComment = false;
              }
              continue;
            }
            if (escape) {
              escape = false;
            } else if (letter === "\\") {
              escape = true;
            } else if (inQuote) {
              if (letter === prevQuote) {
                inQuote = false;
              }
            } else if (letter === '"' || letter === "'") {
              inQuote = true;
              prevQuote = letter;
            } else if (letter === "/" && string[i + 1] === "*") {
              current += "/*";
              i += 1;
              inComment = true;
              continue;
            } else if (letter === "(") {
              func += 1;
            } else if (letter === ")") {
              if (func > 0) func -= 1;
            } else if (func === 0) {
              if (separators.includes(letter)) split = true;
            }
            if (split) {
              let value2 = current.trim();
              if (last || value2 !== "") array.push(value2);
              current = "";
              split = false;
            } else {
              current += letter;
            }
          }
          let value = current.trim();
          if (last || value !== "") array.push(value);
          return array;
        }
      };
      module.exports = list;
      list.default = list;
    }
  });

  // node_modules/postcss/lib/rule.js
  var require_rule = __commonJS({
    "node_modules/postcss/lib/rule.js"(exports, module) {
      "use strict";
      var Container = require_container();
      var list = require_list();
      var Rule = class extends Container {
        get selectors() {
          return list.comma(this.selector);
        }
        set selectors(values) {
          let match = this.selector ? this.selector.match(/,\s*/) : null;
          let sep = match ? match[0] : "," + this.raw("between", "beforeOpen");
          this.selector = values.join(sep);
        }
        constructor(defaults) {
          super(defaults);
          this.type = "rule";
          if (!this.nodes) this.nodes = [];
        }
      };
      module.exports = Rule;
      Rule.default = Rule;
      Container.registerRule(Rule);
    }
  });

  // node_modules/postcss/lib/fromJSON.js
  var require_fromJSON = __commonJS({
    "node_modules/postcss/lib/fromJSON.js"(exports, module) {
      "use strict";
      var AtRule = require_at_rule();
      var Comment = require_comment();
      var Declaration = require_declaration();
      var Input = require_input();
      var PreviousMap = require_previous_map();
      var Root = require_root();
      var Rule = require_rule();
      function hydrateInputs(json, inputs) {
        if (!json.inputs) return inputs;
        return json.inputs.map((input) => {
          let inputHydrated = { ...input, __proto__: Input.prototype };
          if (inputHydrated.map) {
            inputHydrated.map = {
              ...inputHydrated.map,
              __proto__: PreviousMap.prototype
            };
          }
          return inputHydrated;
        });
      }
      function constructNode(json, inputs, children) {
        let defaults = { ...json };
        delete defaults.inputs;
        delete defaults.nodes;
        if (defaults.source) {
          let { inputId, ...source } = defaults.source;
          defaults.source = source;
          if (inputId != null) {
            defaults.source.input = inputs[inputId];
          }
        }
        let node;
        if (defaults.type === "root") {
          node = new Root(defaults);
        } else if (defaults.type === "decl") {
          node = new Declaration(defaults);
        } else if (defaults.type === "rule") {
          node = new Rule(defaults);
        } else if (defaults.type === "comment") {
          node = new Comment(defaults);
        } else if (defaults.type === "atrule") {
          node = new AtRule(defaults);
        } else {
          throw new Error("Unknown node type: " + json.type);
        }
        if (children) {
          node.nodes = children;
          for (let child of children) child.parent = node;
        }
        return node;
      }
      function fromJSON(json, inputs) {
        if (Array.isArray(json)) return json.map((n) => fromJSON(n));
        let result;
        let stack = [
          { childIndex: 0, children: [], inputs: hydrateInputs(json, inputs), json }
        ];
        while (stack.length > 0) {
          let frame = stack[stack.length - 1];
          let jsonNodes = frame.json.nodes;
          if (jsonNodes && frame.childIndex < jsonNodes.length) {
            let childJson = jsonNodes[frame.childIndex];
            frame.childIndex += 1;
            stack.push({
              childIndex: 0,
              children: [],
              inputs: hydrateInputs(childJson, frame.inputs),
              json: childJson
            });
            continue;
          }
          stack.pop();
          let node = constructNode(
            frame.json,
            frame.inputs,
            jsonNodes ? frame.children : void 0
          );
          if (stack.length > 0) {
            stack[stack.length - 1].children.push(node);
          } else {
            result = node;
          }
        }
        return result;
      }
      module.exports = fromJSON;
      fromJSON.default = fromJSON;
    }
  });

  // node_modules/postcss/lib/map-generator.js
  var require_map_generator = __commonJS({
    "node_modules/postcss/lib/map-generator.js"(exports, module) {
      "use strict";
      var { dirname, relative, resolve, sep } = require_path();
      var { SourceMapConsumer, SourceMapGenerator } = require_source_map();
      var { pathToFileURL } = require_url();
      var Input = require_input();
      var sourceMapAvailable = Boolean(SourceMapConsumer && SourceMapGenerator);
      var pathAvailable = Boolean(dirname && resolve && relative && sep);
      var MapGenerator = class {
        constructor(stringify, root, opts, cssString) {
          this.stringify = stringify;
          this.mapOpts = opts.map || {};
          this.root = root;
          this.opts = opts;
          this.css = cssString;
          this.originalCSS = cssString;
          this.usesFileUrls = !this.mapOpts.from && this.mapOpts.absolute;
          this.memoizedFileURLs = /* @__PURE__ */ new Map();
          this.memoizedPaths = /* @__PURE__ */ new Map();
          this.memoizedURLs = /* @__PURE__ */ new Map();
        }
        addAnnotation() {
          let content;
          if (this.isInline()) {
            content = "data:application/json;base64," + this.toBase64(this.map.toString());
          } else if (typeof this.mapOpts.annotation === "string") {
            content = this.mapOpts.annotation;
          } else if (typeof this.mapOpts.annotation === "function") {
            content = this.mapOpts.annotation(this.opts.to, this.root);
          } else {
            content = this.outputFile() + ".map";
          }
          let eol = "\n";
          if (this.css.includes("\r\n")) eol = "\r\n";
          this.css += eol + "/*# sourceMappingURL=" + content + " */";
        }
        applyPrevMaps() {
          for (let prev of this.previous()) {
            let from = this.toUrl(this.path(prev.file));
            let root = prev.root || dirname(prev.file);
            let map;
            if (this.mapOpts.sourcesContent === false) {
              map = new SourceMapConsumer(prev.text);
              if (map.sourcesContent) {
                map.sourcesContent = null;
              }
            } else {
              map = prev.consumer();
            }
            this.map.applySourceMap(map, from, this.toUrl(this.path(root)));
          }
        }
        clearAnnotation() {
          if (this.mapOpts.annotation === false) return;
          if (this.root) {
            let node;
            for (let i = this.root.nodes.length - 1; i >= 0; i--) {
              node = this.root.nodes[i];
              if (node.type !== "comment") continue;
              if (node.text.startsWith("# sourceMappingURL=")) {
                this.root.removeChild(i);
              }
            }
          } else if (this.css) {
            let annotation = "/*# sourceMappingURL=";
            let css = "";
            let cursor = 0;
            let startIndex;
            while ((startIndex = this.css.indexOf(annotation, cursor)) !== -1) {
              let endIndex = this.css.indexOf("*/", startIndex + annotation.length);
              if (endIndex === -1) break;
              if (endIndex + 2 === this.css.length || /[\t\n\f\r ]/.test(this.css[endIndex + 2])) {
                while (startIndex > cursor && (this.css[startIndex - 1] === "\n" || this.css[startIndex - 1] === "\r")) {
                  startIndex--;
                }
              }
              css += this.css.slice(cursor, startIndex);
              cursor = endIndex + 2;
            }
            if (cursor > 0) this.css = css + this.css.slice(cursor);
          }
        }
        generate() {
          this.clearAnnotation();
          if (pathAvailable && sourceMapAvailable && this.isMap()) {
            return this.generateMap();
          } else {
            let result = "";
            this.stringify(this.root, (i) => {
              result += i;
            });
            return [result];
          }
        }
        generateMap() {
          if (this.root) {
            this.generateString();
          } else if (this.previous().length === 1) {
            let prev = this.previous()[0].consumer();
            prev.file = this.outputFile();
            this.map = SourceMapGenerator.fromSourceMap(prev, {
              ignoreInvalidMapping: true
            });
          } else {
            this.map = new SourceMapGenerator({
              file: this.outputFile(),
              ignoreInvalidMapping: true
            });
            this.map.addMapping({
              generated: { column: 0, line: 1 },
              original: { column: 0, line: 1 },
              source: this.opts.from ? this.toUrl(this.path(this.opts.from)) : "<no source>"
            });
          }
          if (this.isSourcesContent()) this.setSourcesContent();
          if (this.root && this.previous().length > 0) this.applyPrevMaps();
          if (this.isAnnotation()) this.addAnnotation();
          if (this.isInline()) {
            return [this.css];
          } else {
            return [this.css, this.map];
          }
        }
        generateString() {
          this.css = "";
          this.map = new SourceMapGenerator({
            file: this.outputFile(),
            ignoreInvalidMapping: true
          });
          let line = 1;
          let column = 1;
          let noSource = "<no source>";
          let mapping = {
            generated: { column: 0, line: 0 },
            original: { column: 0, line: 0 },
            source: ""
          };
          let last, lines;
          this.stringify(this.root, (str, node, type) => {
            this.css += str;
            if (node && type !== "end") {
              mapping.generated.line = line;
              mapping.generated.column = column - 1;
              if (node.source && node.source.start) {
                mapping.source = this.sourcePath(node);
                mapping.original.line = node.source.start.line;
                mapping.original.column = node.source.start.column - 1;
                this.map.addMapping(mapping);
              } else {
                mapping.source = noSource;
                mapping.original.line = 1;
                mapping.original.column = 0;
                this.map.addMapping(mapping);
              }
            }
            lines = str.match(/\n/g);
            if (lines) {
              line += lines.length;
              last = str.lastIndexOf("\n");
              column = str.length - last;
            } else {
              column += str.length;
            }
            if (node && type !== "start") {
              let p = node.parent || { raws: {} };
              let childless = node.type === "decl" || node.type === "atrule" && !node.nodes;
              if (!childless || node !== p.last || p.raws.semicolon) {
                if (node.source && node.source.end) {
                  mapping.source = this.sourcePath(node);
                  mapping.original.line = node.source.end.line;
                  mapping.original.column = node.source.end.column - 1;
                  mapping.generated.line = line;
                  mapping.generated.column = column - 2;
                  this.map.addMapping(mapping);
                } else {
                  mapping.source = noSource;
                  mapping.original.line = 1;
                  mapping.original.column = 0;
                  mapping.generated.line = line;
                  mapping.generated.column = column - 1;
                  this.map.addMapping(mapping);
                }
              }
            }
          });
        }
        isAnnotation() {
          if (this.isInline()) {
            return true;
          }
          if (typeof this.mapOpts.annotation !== "undefined") {
            return this.mapOpts.annotation;
          }
          if (this.previous().length) {
            return this.previous().some((i) => i.annotation);
          }
          return true;
        }
        isInline() {
          if (typeof this.mapOpts.inline !== "undefined") {
            return this.mapOpts.inline;
          }
          let annotation = this.mapOpts.annotation;
          if (typeof annotation !== "undefined" && annotation !== true) {
            return false;
          }
          if (this.previous().length) {
            return this.previous().some((i) => i.inline);
          }
          return true;
        }
        isMap() {
          if (typeof this.opts.map !== "undefined") {
            return !!this.opts.map;
          }
          return this.previous().length > 0;
        }
        isSourcesContent() {
          if (typeof this.mapOpts.sourcesContent !== "undefined") {
            return this.mapOpts.sourcesContent;
          }
          if (this.previous().length) {
            return this.previous().some((i) => i.withContent());
          }
          return true;
        }
        outputFile() {
          if (this.opts.to) {
            return this.path(this.opts.to);
          } else if (this.opts.from) {
            return this.path(this.opts.from);
          } else {
            return "to.css";
          }
        }
        path(file) {
          if (this.mapOpts.absolute) return file;
          if (file.charCodeAt(0) === 60) return file;
          if (/^\w+:\/\//.test(file)) return file;
          let cached = this.memoizedPaths.get(file);
          if (cached) return cached;
          let from = this.opts.to ? dirname(this.opts.to) : ".";
          if (typeof this.mapOpts.annotation === "string") {
            from = dirname(resolve(from, this.mapOpts.annotation));
          }
          let path = relative(from, file);
          this.memoizedPaths.set(file, path);
          return path;
        }
        previous() {
          if (!this.previousMaps) {
            this.previousMaps = [];
            if (this.root) {
              this.root.walk((node) => {
                if (node.source && node.source.input.map) {
                  let map = node.source.input.map;
                  if (!this.previousMaps.includes(map)) {
                    this.previousMaps.push(map);
                  }
                }
              });
            } else {
              let input = new Input(this.originalCSS, this.opts);
              if (input.map) this.previousMaps.push(input.map);
            }
          }
          return this.previousMaps;
        }
        setSourcesContent() {
          let already = {};
          if (this.root) {
            this.root.walk((node) => {
              if (node.source) {
                let from = node.source.input.from;
                if (from && !already[from]) {
                  already[from] = true;
                  let fromUrl = this.usesFileUrls ? this.toFileUrl(from) : this.toUrl(this.path(from));
                  this.map.setSourceContent(fromUrl, node.source.input.css);
                }
              }
            });
          } else if (this.css) {
            let from = this.opts.from ? this.toUrl(this.path(this.opts.from)) : "<no source>";
            this.map.setSourceContent(from, this.css);
          }
        }
        sourcePath(node) {
          if (this.mapOpts.from) {
            return this.toUrl(this.mapOpts.from);
          } else if (this.usesFileUrls) {
            return this.toFileUrl(node.source.input.from);
          } else {
            return this.toUrl(this.path(node.source.input.from));
          }
        }
        toBase64(str) {
          if (Buffer) {
            return Buffer.from(str).toString("base64");
          } else {
            return window.btoa(unescape(encodeURIComponent(str)));
          }
        }
        toFileUrl(path) {
          let cached = this.memoizedFileURLs.get(path);
          if (cached) return cached;
          if (pathToFileURL) {
            let fileURL = pathToFileURL(path).toString();
            this.memoizedFileURLs.set(path, fileURL);
            return fileURL;
          } else {
            throw new Error(
              "`map.absolute` option is not available in this PostCSS build"
            );
          }
        }
        toUrl(path) {
          let cached = this.memoizedURLs.get(path);
          if (cached) return cached;
          if (sep === "\\") {
            path = path.replace(/\\/g, "/");
          }
          let url = encodeURI(path).replace(/[#?]/g, encodeURIComponent);
          this.memoizedURLs.set(path, url);
          return url;
        }
      };
      module.exports = MapGenerator;
    }
  });

  // node_modules/postcss/lib/tokenize.js
  var require_tokenize = __commonJS({
    "node_modules/postcss/lib/tokenize.js"(exports, module) {
      "use strict";
      var SINGLE_QUOTE = "'".charCodeAt(0);
      var DOUBLE_QUOTE = '"'.charCodeAt(0);
      var BACKSLASH = "\\".charCodeAt(0);
      var SLASH = "/".charCodeAt(0);
      var NEWLINE = "\n".charCodeAt(0);
      var SPACE = " ".charCodeAt(0);
      var FEED = "\f".charCodeAt(0);
      var TAB = "	".charCodeAt(0);
      var CR = "\r".charCodeAt(0);
      var OPEN_SQUARE = "[".charCodeAt(0);
      var CLOSE_SQUARE = "]".charCodeAt(0);
      var OPEN_PARENTHESES = "(".charCodeAt(0);
      var CLOSE_PARENTHESES = ")".charCodeAt(0);
      var OPEN_CURLY = "{".charCodeAt(0);
      var CLOSE_CURLY = "}".charCodeAt(0);
      var SEMICOLON = ";".charCodeAt(0);
      var ASTERISK = "*".charCodeAt(0);
      var COLON = ":".charCodeAt(0);
      var AT = "@".charCodeAt(0);
      var RE_AT_END = /[\t\n\f\r "#'()/;[\\\]{}]/g;
      var RE_WORD_END = /[\t\n\f\r !"#'():;@[\\\]{}]|\/(?=\*)/g;
      var RE_BAD_BRACKET = /.[\r\n"'(/\\]/;
      var RE_HEX_ESCAPE = /[\da-f]/i;
      var RE_URL_NAME = /(^|[\t\n\f\r "'(),/:;[\]{}])url$/i;
      var RE_QUOTED = /[\t\n\f\r ]*["']/y;
      module.exports = function tokenizer(input, options = {}) {
        let css = input.css.valueOf();
        let ignore = options.ignoreErrors;
        let code, content, escape, next, quote;
        let currentToken, escaped, escapePos;
        let length = css.length;
        let pos = 0;
        let returned = [];
        let lastBadParen = -1;
        function position() {
          return pos;
        }
        function unclosed(what) {
          throw input.error("Unclosed " + what, pos);
        }
        function endOfFile() {
          return returned.length === 0 && pos >= length;
        }
        function nextToken(opts) {
          if (returned.length) return returned.pop();
          if (pos >= length) return;
          let ignoreUnclosed = opts ? opts.ignoreUnclosed : false;
          code = css.charCodeAt(pos);
          switch (code) {
            case NEWLINE:
            case SPACE:
            case TAB:
            case CR:
            case FEED: {
              next = pos;
              do {
                next += 1;
                code = css.charCodeAt(next);
              } while (code === SPACE || code === NEWLINE || code === TAB || code === CR || code === FEED);
              currentToken = ["space", css.slice(pos, next)];
              pos = next - 1;
              break;
            }
            case OPEN_SQUARE:
            case CLOSE_SQUARE:
            case OPEN_CURLY:
            case CLOSE_CURLY:
            case COLON:
            case SEMICOLON:
            case CLOSE_PARENTHESES: {
              let controlChar = String.fromCharCode(code);
              currentToken = [controlChar, controlChar, pos];
              break;
            }
            case OPEN_PARENTHESES: {
              RE_QUOTED.lastIndex = pos + 1;
              if (RE_URL_NAME.test(css.substring(pos - 4, pos)) && !RE_QUOTED.test(css)) {
                next = pos;
                do {
                  escaped = false;
                  next = css.indexOf(")", next + 1);
                  if (next === -1) {
                    if (ignore || ignoreUnclosed) {
                      next = pos;
                      break;
                    } else {
                      unclosed("bracket");
                    }
                  }
                  escapePos = next;
                  while (css.charCodeAt(escapePos - 1) === BACKSLASH) {
                    escapePos -= 1;
                    escaped = !escaped;
                  }
                } while (escaped);
                currentToken = ["brackets", css.slice(pos, next + 1), pos, next];
                pos = next;
              } else if (pos <= lastBadParen) {
                currentToken = ["(", "(", pos];
              } else {
                next = css.indexOf(")", pos + 1);
                content = css.slice(pos, next + 1);
                if (next === -1 || RE_BAD_BRACKET.test(content)) {
                  lastBadParen = next === -1 ? length : next;
                  currentToken = ["(", "(", pos];
                } else {
                  currentToken = ["brackets", content, pos, next];
                  pos = next;
                }
              }
              break;
            }
            case SINGLE_QUOTE:
            case DOUBLE_QUOTE: {
              quote = code === SINGLE_QUOTE ? "'" : '"';
              next = pos;
              do {
                escaped = false;
                next = css.indexOf(quote, next + 1);
                if (next === -1) {
                  if (ignore || ignoreUnclosed) {
                    next = pos + 1;
                    break;
                  } else {
                    unclosed("string");
                  }
                }
                escapePos = next;
                while (css.charCodeAt(escapePos - 1) === BACKSLASH) {
                  escapePos -= 1;
                  escaped = !escaped;
                }
              } while (escaped);
              currentToken = ["string", css.slice(pos, next + 1), pos, next];
              pos = next;
              break;
            }
            case AT: {
              RE_AT_END.lastIndex = pos + 1;
              RE_AT_END.test(css);
              if (RE_AT_END.lastIndex === 0) {
                next = css.length - 1;
              } else {
                next = RE_AT_END.lastIndex - 2;
              }
              currentToken = ["at-word", css.slice(pos, next + 1), pos, next];
              pos = next;
              break;
            }
            case BACKSLASH: {
              next = pos;
              escape = true;
              while (css.charCodeAt(next + 1) === BACKSLASH) {
                next += 1;
                escape = !escape;
              }
              code = css.charCodeAt(next + 1);
              if (escape && code !== SLASH && code !== SPACE && code !== NEWLINE && code !== TAB && code !== CR && code !== FEED) {
                next += 1;
                if (RE_HEX_ESCAPE.test(css.charAt(next))) {
                  while (RE_HEX_ESCAPE.test(css.charAt(next + 1))) {
                    next += 1;
                  }
                  code = css.charCodeAt(next + 1);
                  if (code === CR && css.charCodeAt(next + 2) === NEWLINE) {
                    next += 2;
                  } else if (code === SPACE || code === NEWLINE || code === TAB || code === CR || code === FEED) {
                    next += 1;
                  }
                }
              }
              currentToken = ["word", css.slice(pos, next + 1), pos, next];
              pos = next;
              break;
            }
            default: {
              if (code === SLASH && css.charCodeAt(pos + 1) === ASTERISK) {
                next = css.indexOf("*/", pos + 2) + 1;
                if (next === 0) {
                  if (ignore || ignoreUnclosed) {
                    next = css.length;
                  } else {
                    unclosed("comment");
                  }
                }
                currentToken = ["comment", css.slice(pos, next + 1), pos, next];
                pos = next;
              } else {
                RE_WORD_END.lastIndex = pos + 1;
                RE_WORD_END.test(css);
                if (RE_WORD_END.lastIndex === 0) {
                  next = css.length - 1;
                } else {
                  next = RE_WORD_END.lastIndex - 2;
                }
                currentToken = ["word", css.slice(pos, next + 1), pos, next];
                pos = next;
              }
              break;
            }
          }
          pos++;
          return currentToken;
        }
        function back(token) {
          returned.push(token);
        }
        return {
          back,
          endOfFile,
          nextToken,
          position
        };
      };
    }
  });

  // node_modules/postcss/lib/parser.js
  var require_parser = __commonJS({
    "node_modules/postcss/lib/parser.js"(exports, module) {
      "use strict";
      var AtRule = require_at_rule();
      var Comment = require_comment();
      var Declaration = require_declaration();
      var Root = require_root();
      var Rule = require_rule();
      var tokenizer = require_tokenize();
      var SAFE_COMMENT_NEIGHBOR = {
        empty: true,
        space: true
      };
      function findLastWithPosition(tokens) {
        for (let i = tokens.length - 1; i >= 0; i--) {
          let token = tokens[i];
          let pos = token[3] || token[2];
          if (pos) return pos;
        }
      }
      function tokensToString(tokens, from, to) {
        let result = "";
        for (let i = from; i < to; i++) result += tokens[i][1];
        return result;
      }
      var Parser = class {
        constructor(input) {
          this.input = input;
          this.root = new Root();
          this.current = this.root;
          this.spaces = "";
          this.semicolon = false;
          this.createTokenizer();
          this.root.source = { input, start: { column: 1, line: 1, offset: 0 } };
        }
        atrule(token) {
          let node = new AtRule();
          node.name = token[1].slice(1);
          if (node.name === "") {
            this.unnamedAtrule(node, token);
          }
          this.init(node, token[2]);
          let type;
          let prev;
          let shift;
          let last = false;
          let open = false;
          let params = [];
          let brackets = [];
          while (!this.tokenizer.endOfFile()) {
            token = this.tokenizer.nextToken();
            type = token[0];
            if (type === "(" || type === "[") {
              brackets.push(type === "(" ? ")" : "]");
            } else if (type === "{" && brackets.length > 0) {
              brackets.push("}");
            } else if (type === brackets[brackets.length - 1]) {
              brackets.pop();
            }
            if (brackets.length === 0) {
              if (type === ";") {
                node.source.end = this.getPosition(token[2]);
                node.source.end.offset++;
                this.semicolon = true;
                break;
              } else if (type === "{") {
                open = true;
                break;
              } else if (type === "}") {
                if (params.length > 0) {
                  shift = params.length - 1;
                  prev = params[shift];
                  while (prev && prev[0] === "space") {
                    prev = params[--shift];
                  }
                  if (prev) {
                    node.source.end = this.getPosition(prev[3] || prev[2]);
                    node.source.end.offset++;
                  }
                }
                this.end(token);
                break;
              } else {
                params.push(token);
              }
            } else {
              params.push(token);
            }
            if (this.tokenizer.endOfFile()) {
              last = true;
              break;
            }
          }
          node.raws.between = this.spacesAndCommentsFromEnd(params);
          if (params.length) {
            node.raws.afterName = this.spacesAndCommentsFromStart(params);
            this.raw(node, "params", params);
            if (last) {
              token = params[params.length - 1];
              node.source.end = this.getPosition(token[3] || token[2]);
              node.source.end.offset++;
              this.spaces = node.raws.between;
              node.raws.between = "";
            }
          } else {
            node.raws.afterName = "";
            node.params = "";
          }
          if (open) {
            node.nodes = [];
            this.current = node;
          }
        }
        checkMissedSemicolon(tokens) {
          let colon = this.colon(tokens);
          if (colon === false) return;
          let founded = 0;
          let token;
          for (let j = colon - 1; j >= 0; j--) {
            token = tokens[j];
            if (token[0] !== "space") {
              founded += 1;
              if (founded === 2) break;
            }
          }
          throw this.input.error(
            "Missed semicolon",
            token[0] === "word" ? token[3] + 1 : token[2]
          );
        }
        colon(tokens) {
          let brackets = 0;
          let prev, token, type;
          for (let [i, element] of tokens.entries()) {
            token = element;
            type = token[0];
            if (type === "(") {
              brackets += 1;
            }
            if (type === ")") {
              brackets -= 1;
            }
            if (brackets === 0 && type === ":") {
              if (!prev) {
                this.doubleColon(token);
              } else if (prev[0] === "word" && prev[1] === "progid") {
                continue;
              } else {
                return i;
              }
            }
            prev = token;
          }
          return false;
        }
        comment(token) {
          let node = new Comment();
          this.init(node, token[2]);
          node.source.end = this.getPosition(token[3] || token[2]);
          node.source.end.offset++;
          let text = token[1].slice(2, -2);
          if (!text.trim()) {
            node.text = "";
            node.raws.left = text;
            node.raws.right = "";
          } else {
            let match = text.match(/^(\s*)([^]*\S)(\s*)$/);
            node.text = match[2];
            node.raws.left = match[1];
            node.raws.right = match[3];
          }
        }
        createTokenizer() {
          this.tokenizer = tokenizer(this.input);
        }
        decl(tokens, customProperty) {
          let node = new Declaration();
          this.init(node, tokens[0][2]);
          let last = tokens[tokens.length - 1];
          if (last[0] === ";") {
            this.semicolon = true;
            tokens.pop();
          }
          node.source.end = this.getPosition(
            last[3] || last[2] || findLastWithPosition(tokens)
          );
          node.source.end.offset++;
          let start = 0;
          while (tokens[start][0] !== "word") {
            if (start === tokens.length - 1) this.unknownWord([tokens[start]]);
            start++;
          }
          node.raws.before += tokensToString(tokens, 0, start);
          node.source.start = this.getPosition(tokens[start][2]);
          let propStart = start;
          while (start < tokens.length) {
            let type = tokens[start][0];
            if (type === ":" || type === "space" || type === "comment") {
              break;
            }
            start++;
          }
          node.prop = tokensToString(tokens, propStart, start);
          let betweenStart = start;
          let token;
          while (start < tokens.length) {
            token = tokens[start];
            start++;
            if (token[0] === ":") break;
            if (token[0] === "word" && /\w/.test(token[1])) {
              this.unknownWord([token]);
            }
          }
          node.raws.between = tokensToString(tokens, betweenStart, start);
          if (node.prop[0] === "_" || node.prop[0] === "*") {
            node.raws.before += node.prop[0];
            node.prop = node.prop.slice(1);
          }
          let firstSpacesStart = start;
          while (start < tokens.length) {
            let next = tokens[start][0];
            if (next !== "space" && next !== "comment") break;
            start++;
          }
          let firstSpaces = tokens.slice(firstSpacesStart, start);
          tokens = tokens.slice(start);
          this.precheckMissedSemicolon(tokens);
          for (let i = tokens.length - 1; i >= 0; i--) {
            token = tokens[i];
            let lower = token[1].toLowerCase();
            if (lower === "!important") {
              node.important = true;
              let string = this.stringFrom(tokens, i);
              string = this.spacesFromEnd(tokens) + string;
              if (string !== " !important") node.raws.important = string;
              break;
            } else if (lower === "important") {
              let j = i - 1;
              while (j >= 0 && (tokens[j][0] === "space" || tokens[j][0] === "comment")) {
                j--;
              }
              if (j >= 0 && tokens[j][0] === "word" && tokens[j][1] === "!") {
                node.important = true;
                let string = this.stringFrom(tokens, j);
                node.raws.important = this.spacesFromEnd(tokens) + string;
                break;
              }
            }
            if (token[0] !== "space" && token[0] !== "comment") {
              break;
            }
          }
          let hasWord = tokens.some((i) => i[0] !== "space" && i[0] !== "comment");
          if (hasWord) {
            node.raws.between += firstSpaces.map((i) => i[1]).join("");
            firstSpaces = [];
          }
          this.raw(node, "value", firstSpaces.concat(tokens), customProperty);
          if (node.value.includes(":") && !customProperty) {
            this.checkMissedSemicolon(tokens);
          }
        }
        doubleColon(token) {
          throw this.input.error(
            "Double colon",
            { offset: token[2] },
            { offset: token[2] + token[1].length }
          );
        }
        emptyRule(token) {
          let node = new Rule();
          this.init(node, token[2]);
          node.selector = "";
          node.raws.between = "";
          this.current = node;
        }
        end(token) {
          if (this.current.nodes && this.current.nodes.length) {
            this.current.raws.semicolon = this.semicolon;
          }
          this.semicolon = false;
          this.current.raws.after = (this.current.raws.after || "") + this.spaces;
          this.spaces = "";
          if (this.current.parent) {
            this.current.source.end = this.getPosition(token[2]);
            this.current.source.end.offset++;
            this.current = this.current.parent;
          } else {
            this.unexpectedClose(token);
          }
        }
        endFile() {
          if (this.current.parent) this.unclosedBlock();
          if (this.current.nodes && this.current.nodes.length) {
            this.current.raws.semicolon = this.semicolon;
          }
          this.current.raws.after = (this.current.raws.after || "") + this.spaces;
          this.root.source.end = this.getPosition(this.tokenizer.position());
        }
        freeSemicolon(token) {
          this.spaces += token[1];
          if (this.current.nodes) {
            let prev = this.current.nodes[this.current.nodes.length - 1];
            if (prev && prev.type === "rule" && !prev.raws.ownSemicolon) {
              prev.raws.ownSemicolon = this.spaces;
              this.spaces = "";
              prev.source.end = this.getPosition(token[2]);
              prev.source.end.offset++;
            }
          }
        }
        // Helpers
        getPosition(offset) {
          let pos = this.input.fromOffset(offset);
          return {
            column: pos.col,
            line: pos.line,
            offset
          };
        }
        init(node, offset) {
          this.current.push(node);
          node.source = {
            input: this.input,
            start: this.getPosition(offset)
          };
          node.raws.before = this.spaces;
          this.spaces = "";
          if (node.type !== "comment") this.semicolon = false;
        }
        other(start) {
          let end = false;
          let type = null;
          let colon = false;
          let bracket = null;
          let brackets = [];
          let customProperty = start[1].startsWith("--");
          let tokens = [];
          let token = start;
          while (token) {
            type = token[0];
            tokens.push(token);
            if (type === "(" || type === "[") {
              if (!bracket) bracket = token;
              brackets.push(type === "(" ? ")" : "]");
            } else if (customProperty && colon && type === "{") {
              if (!bracket) bracket = token;
              brackets.push("}");
            } else if (brackets.length === 0) {
              if (type === ";") {
                if (colon) {
                  this.decl(tokens, customProperty);
                  return;
                } else {
                  break;
                }
              } else if (type === "{") {
                this.rule(tokens);
                return;
              } else if (type === "}") {
                this.tokenizer.back(tokens.pop());
                end = true;
                break;
              } else if (type === ":") {
                colon = true;
              }
            } else if (type === brackets[brackets.length - 1]) {
              brackets.pop();
              if (brackets.length === 0) bracket = null;
            }
            token = this.tokenizer.nextToken();
          }
          if (this.tokenizer.endOfFile()) end = true;
          if (brackets.length > 0) this.unclosedBracket(bracket);
          if (end && colon) {
            if (!customProperty) {
              while (tokens.length) {
                token = tokens[tokens.length - 1][0];
                if (token !== "space" && token !== "comment") break;
                this.tokenizer.back(tokens.pop());
              }
            }
            this.decl(tokens, customProperty);
          } else {
            this.unknownWord(tokens);
          }
        }
        parse() {
          let token;
          while (!this.tokenizer.endOfFile()) {
            token = this.tokenizer.nextToken();
            switch (token[0]) {
              case "space":
                this.spaces += token[1];
                break;
              case ";":
                this.freeSemicolon(token);
                break;
              case "}":
                this.end(token);
                break;
              case "comment":
                this.comment(token);
                break;
              case "at-word":
                this.atrule(token);
                break;
              case "{":
                this.emptyRule(token);
                break;
              default:
                this.other(token);
                break;
            }
          }
          this.endFile();
        }
        precheckMissedSemicolon() {
        }
        raw(node, prop, tokens, customProperty) {
          let token, type;
          let length = tokens.length;
          let value = "";
          let last = "";
          let clean = true;
          let next, prev;
          for (let i = 0; i < length; i += 1) {
            token = tokens[i];
            type = token[0];
            if (type === "space" && i === length - 1 && !customProperty) {
              clean = false;
            } else if (type === "comment") {
              prev = tokens[i - 1] ? tokens[i - 1][0] : "empty";
              next = tokens[i + 1] ? tokens[i + 1][0] : "empty";
              if (!SAFE_COMMENT_NEIGHBOR[prev] && !SAFE_COMMENT_NEIGHBOR[next]) {
                if (last === ",") {
                  clean = false;
                } else {
                  value += token[1];
                  last = token[1].slice(-1);
                }
              } else {
                clean = false;
              }
            } else {
              value += token[1];
              last = token[1].slice(-1);
            }
          }
          if (!clean) {
            let raw = tokens.reduce((all, i) => all + i[1], "");
            node.raws[prop] = { raw, value };
          }
          node[prop] = value;
        }
        rule(tokens) {
          tokens.pop();
          let node = new Rule();
          this.init(node, tokens[0][2]);
          node.raws.between = this.spacesAndCommentsFromEnd(tokens);
          this.raw(node, "selector", tokens);
          this.current = node;
        }
        spacesAndCommentsFromEnd(tokens) {
          let lastTokenType;
          let spaces = "";
          while (tokens.length) {
            lastTokenType = tokens[tokens.length - 1][0];
            if (lastTokenType !== "space" && lastTokenType !== "comment") break;
            spaces = tokens.pop()[1] + spaces;
          }
          return spaces;
        }
        // Errors
        spacesAndCommentsFromStart(tokens) {
          let next;
          let spaces = "";
          while (tokens.length) {
            next = tokens[0][0];
            if (next !== "space" && next !== "comment") break;
            spaces += tokens.shift()[1];
          }
          return spaces;
        }
        spacesFromEnd(tokens) {
          let lastTokenType;
          let spaces = "";
          while (tokens.length) {
            lastTokenType = tokens[tokens.length - 1][0];
            if (lastTokenType !== "space") break;
            spaces = tokens.pop()[1] + spaces;
          }
          return spaces;
        }
        stringFrom(tokens, from) {
          let result = "";
          for (let i = from; i < tokens.length; i++) {
            result += tokens[i][1];
          }
          tokens.splice(from, tokens.length - from);
          return result;
        }
        unclosedBlock() {
          let pos = this.current.source.start;
          throw this.input.error("Unclosed block", pos.line, pos.column);
        }
        unclosedBracket(bracket) {
          throw this.input.error(
            "Unclosed bracket",
            { offset: bracket[2] },
            { offset: bracket[2] + 1 }
          );
        }
        unexpectedClose(token) {
          throw this.input.error(
            "Unexpected }",
            { offset: token[2] },
            { offset: token[2] + 1 }
          );
        }
        unknownWord(tokens) {
          throw this.input.error(
            "Unknown word " + tokens[0][1],
            { offset: tokens[0][2] },
            { offset: tokens[0][2] + tokens[0][1].length }
          );
        }
        unnamedAtrule(node, token) {
          throw this.input.error(
            "At-rule without name",
            { offset: token[2] },
            { offset: token[2] + token[1].length }
          );
        }
      };
      module.exports = Parser;
    }
  });

  // node_modules/postcss/lib/parse.js
  var require_parse = __commonJS({
    "node_modules/postcss/lib/parse.js"(exports, module) {
      "use strict";
      var Container = require_container();
      var Input = require_input();
      var Parser = require_parser();
      function parse(css, opts) {
        let input = new Input(css, opts);
        let parser = new Parser(input);
        try {
          parser.parse();
        } catch (e) {
          if (true) {
            if (e.name === "CssSyntaxError" && opts && opts.from) {
              if (/\.scss$/i.test(opts.from)) {
                e.message += "\nYou tried to parse SCSS with the standard CSS parser; try again with the postcss-scss parser";
              } else if (/\.sass/i.test(opts.from)) {
                e.message += "\nYou tried to parse Sass with the standard CSS parser; try again with the postcss-sass parser";
              } else if (/\.less$/i.test(opts.from)) {
                e.message += "\nYou tried to parse Less with the standard CSS parser; try again with the postcss-less parser";
              }
            }
          }
          throw e;
        }
        return parser.root;
      }
      module.exports = parse;
      parse.default = parse;
      Container.registerParse(parse);
    }
  });

  // node_modules/postcss/lib/warning.js
  var require_warning = __commonJS({
    "node_modules/postcss/lib/warning.js"(exports, module) {
      "use strict";
      var Container = require_container();
      var { my } = require_symbols();
      var Warning = class {
        constructor(text, opts = {}) {
          this.type = "warning";
          this.text = text;
          if (opts.node && opts.node.source) {
            if (!opts.node[my]) {
              Container.rebuild(opts.node);
            }
            let range = opts.node.rangeBy(opts);
            this.line = range.start.line;
            this.column = range.start.column;
            this.endLine = range.end.line;
            this.endColumn = range.end.column;
          }
          for (let opt in opts) this[opt] = opts[opt];
        }
        toString() {
          if (this.node) {
            return this.node.error(this.text, {
              index: this.index,
              plugin: this.plugin,
              start: this.start,
              word: this.word
            }).message;
          }
          if (this.plugin) {
            return this.plugin + ": " + this.text;
          }
          return this.text;
        }
      };
      module.exports = Warning;
      Warning.default = Warning;
    }
  });

  // node_modules/postcss/lib/result.js
  var require_result = __commonJS({
    "node_modules/postcss/lib/result.js"(exports, module) {
      "use strict";
      var Warning = require_warning();
      var Result = class {
        get content() {
          return this.css;
        }
        constructor(processor, root, opts) {
          this.processor = processor;
          this.messages = [];
          this.root = root;
          this.opts = opts;
          this.css = "";
          this.map = void 0;
        }
        toString() {
          return this.css;
        }
        warn(text, opts = {}) {
          if (!opts.plugin) {
            if (this.lastPlugin && this.lastPlugin.postcssPlugin) {
              opts.plugin = this.lastPlugin.postcssPlugin;
            }
          }
          let warning = new Warning(text, opts);
          this.messages.push(warning);
          return warning;
        }
        warnings() {
          return this.messages.filter((i) => i.type === "warning");
        }
      };
      module.exports = Result;
      Result.default = Result;
    }
  });

  // node_modules/postcss/lib/warn-once.js
  var require_warn_once = __commonJS({
    "node_modules/postcss/lib/warn-once.js"(exports, module) {
      "use strict";
      var printed = {};
      module.exports = function warnOnce(message) {
        if (printed[message]) return;
        printed[message] = true;
        if (typeof console !== "undefined" && console.warn) {
          console.warn(message);
        }
      };
    }
  });

  // node_modules/postcss/lib/lazy-result.js
  var require_lazy_result = __commonJS({
    "node_modules/postcss/lib/lazy-result.js"(exports, module) {
      "use strict";
      var Container = require_container();
      var Document = require_document();
      var MapGenerator = require_map_generator();
      var parse = require_parse();
      var Result = require_result();
      var Root = require_root();
      var stringify = require_stringify();
      var { isClean, my } = require_symbols();
      var warnOnce = require_warn_once();
      var TYPE_TO_CLASS_NAME = {
        atrule: "AtRule",
        comment: "Comment",
        decl: "Declaration",
        document: "Document",
        root: "Root",
        rule: "Rule"
      };
      var PLUGIN_PROPS = {
        AtRule: true,
        AtRuleExit: true,
        Comment: true,
        CommentExit: true,
        Declaration: true,
        DeclarationExit: true,
        Document: true,
        DocumentExit: true,
        Once: true,
        OnceExit: true,
        postcssPlugin: true,
        prepare: true,
        Root: true,
        RootExit: true,
        Rule: true,
        RuleExit: true
      };
      var NOT_VISITORS = {
        Once: true,
        postcssPlugin: true,
        prepare: true
      };
      var CHILDREN = 0;
      function isPromise(obj) {
        return typeof obj === "object" && typeof obj.then === "function";
      }
      function getEvents(node) {
        let key = false;
        let type = TYPE_TO_CLASS_NAME[node.type];
        if (node.type === "decl") {
          key = node.prop.toLowerCase();
        } else if (node.type === "atrule") {
          key = node.name.toLowerCase();
        }
        if (key && node.append) {
          return [
            type,
            type + "-" + key,
            CHILDREN,
            type + "Exit",
            type + "Exit-" + key
          ];
        } else if (key) {
          return [type, type + "-" + key, type + "Exit", type + "Exit-" + key];
        } else if (node.append) {
          return [type, CHILDREN, type + "Exit"];
        } else {
          return [type, type + "Exit"];
        }
      }
      function toStack(node) {
        let events;
        if (node.type === "document") {
          events = ["Document", CHILDREN, "DocumentExit"];
        } else if (node.type === "root") {
          events = ["Root", CHILDREN, "RootExit"];
        } else {
          events = getEvents(node);
        }
        return {
          eventIndex: 0,
          events,
          iterator: 0,
          node,
          visitorIndex: 0,
          visitors: []
        };
      }
      function cleanMarks(node) {
        let stack = [node];
        while (stack.length > 0) {
          let next = stack.pop();
          next[isClean] = false;
          if (next.nodes) {
            for (let i of next.nodes) stack.push(i);
          }
        }
        return node;
      }
      var postcss = {};
      var LazyResult = class _LazyResult {
        get content() {
          return this.stringify().content;
        }
        get css() {
          return this.stringify().css;
        }
        get map() {
          return this.stringify().map;
        }
        get messages() {
          return this.sync().messages;
        }
        get opts() {
          return this.result.opts;
        }
        get processor() {
          return this.result.processor;
        }
        get root() {
          return this.sync().root;
        }
        get [Symbol.toStringTag]() {
          return "LazyResult";
        }
        constructor(processor, css, opts) {
          this.stringified = false;
          this.processed = false;
          let root;
          if (typeof css === "object" && css !== null && (css.type === "root" || css.type === "document")) {
            root = cleanMarks(css);
          } else if (css instanceof _LazyResult || css instanceof Result) {
            root = cleanMarks(css.root);
            if (css.map) {
              if (typeof opts.map === "undefined") opts.map = {};
              if (!opts.map.inline) opts.map.inline = false;
              opts.map.prev = css.map;
            }
          } else {
            let parser = parse;
            if (opts.syntax) parser = opts.syntax.parse;
            if (opts.parser) parser = opts.parser;
            if (parser.parse) parser = parser.parse;
            try {
              root = parser(css, opts);
            } catch (error) {
              this.processed = true;
              this.error = error;
            }
            if (root && !root[my]) {
              Container.rebuild(root);
            }
          }
          this.result = new Result(processor, root, opts);
          this.helpers = { ...postcss, postcss, result: this.result };
          this.plugins = this.processor.plugins.map((plugin) => {
            if (typeof plugin === "object" && plugin.prepare) {
              return { ...plugin, ...plugin.prepare(this.result) };
            } else {
              return plugin;
            }
          });
        }
        async() {
          if (this.error) return Promise.reject(this.error);
          if (this.processed) return Promise.resolve(this.result);
          if (!this.processing) {
            this.processing = this.runAsync();
          }
          return this.processing;
        }
        catch(onRejected) {
          return this.async().catch(onRejected);
        }
        finally(onFinally) {
          return this.async().finally(onFinally);
        }
        getAsyncError() {
          throw new Error("Use process(css).then(cb) to work with async plugins");
        }
        handleError(error, node) {
          let plugin = this.result.lastPlugin;
          try {
            if (node) node.addToError(error);
            this.error = error;
            if (error.name === "CssSyntaxError" && !error.plugin) {
              error.plugin = plugin.postcssPlugin;
              error.setMessage();
            } else if (plugin.postcssVersion) {
              if (true) {
                let pluginName = plugin.postcssPlugin;
                let pluginVer = plugin.postcssVersion;
                let runtimeVer = this.result.processor.version;
                let a = pluginVer.split(".");
                let b = runtimeVer.split(".");
                if (a[0] !== b[0] || parseInt(a[1]) > parseInt(b[1])) {
                  console.error(
                    "Unknown error from PostCSS plugin. Your current PostCSS version is " + runtimeVer + ", but " + pluginName + " uses " + pluginVer + ". Perhaps this is the source of the error below."
                  );
                }
              }
            }
          } catch (err) {
            if (console && console.error) console.error(err);
          }
          return error;
        }
        prepareVisitors() {
          this.listeners = {};
          let add = (plugin, type, cb) => {
            if (!this.listeners[type]) this.listeners[type] = [];
            this.listeners[type].push([plugin, cb]);
          };
          for (let plugin of this.plugins) {
            if (typeof plugin === "object") {
              for (let event in plugin) {
                if (!PLUGIN_PROPS[event] && /^[A-Z]/.test(event)) {
                  throw new Error(
                    `Unknown event ${event} in ${plugin.postcssPlugin}. Try to update PostCSS (${this.processor.version} now).`
                  );
                }
                if (!NOT_VISITORS[event]) {
                  if (typeof plugin[event] === "object") {
                    for (let filter in plugin[event]) {
                      if (filter === "*") {
                        add(plugin, event, plugin[event][filter]);
                      } else {
                        add(
                          plugin,
                          event + "-" + filter.toLowerCase(),
                          plugin[event][filter]
                        );
                      }
                    }
                  } else if (typeof plugin[event] === "function") {
                    add(plugin, event, plugin[event]);
                  }
                }
              }
            }
          }
          this.hasListener = Object.keys(this.listeners).length > 0;
        }
        async runAsync() {
          this.plugin = 0;
          for (let i = 0; i < this.plugins.length; i++) {
            let plugin = this.plugins[i];
            let promise = this.runOnRoot(plugin);
            if (isPromise(promise)) {
              try {
                await promise;
              } catch (error) {
                throw this.handleError(error);
              }
            }
          }
          this.prepareVisitors();
          if (this.hasListener) {
            let root = this.result.root;
            while (!root[isClean]) {
              root[isClean] = true;
              let stack = [toStack(root)];
              while (stack.length > 0) {
                let promise = this.visitTick(stack);
                if (isPromise(promise)) {
                  try {
                    await promise;
                  } catch (e) {
                    let node = stack[stack.length - 1].node;
                    throw this.handleError(e, node);
                  }
                }
              }
            }
            if (this.listeners.OnceExit) {
              for (let [plugin, visitor] of this.listeners.OnceExit) {
                this.result.lastPlugin = plugin;
                try {
                  if (root.type === "document") {
                    let roots = root.nodes.map(
                      (subRoot) => visitor(subRoot, this.helpers)
                    );
                    await Promise.all(roots);
                  } else {
                    await visitor(root, this.helpers);
                  }
                } catch (e) {
                  throw this.handleError(e);
                }
              }
            }
          }
          this.processed = true;
          return this.stringify();
        }
        runOnRoot(plugin) {
          this.result.lastPlugin = plugin;
          try {
            if (typeof plugin === "object" && plugin.Once) {
              if (this.result.root.type === "document") {
                let roots = this.result.root.nodes.map(
                  (root) => plugin.Once(root, this.helpers)
                );
                if (isPromise(roots[0])) {
                  return Promise.all(roots);
                }
                return roots;
              }
              return plugin.Once(this.result.root, this.helpers);
            } else if (typeof plugin === "function") {
              return plugin(this.result.root, this.result);
            }
          } catch (error) {
            throw this.handleError(error);
          }
        }
        stringify() {
          if (this.error) throw this.error;
          if (this.stringified) return this.result;
          this.stringified = true;
          this.sync();
          let opts = this.result.opts;
          let str = stringify;
          if (opts.syntax) str = opts.syntax.stringify;
          if (opts.stringifier) str = opts.stringifier;
          if (str.stringify) str = str.stringify;
          let rootSource = this.result.root.source;
          if (opts.map === void 0 && !(rootSource && rootSource.input && rootSource.input.map)) {
            let result = "";
            str(this.result.root, (i) => {
              result += i;
            });
            this.result.css = result;
            return this.result;
          }
          let map = new MapGenerator(str, this.result.root, this.result.opts);
          let data = map.generate();
          this.result.css = data[0];
          this.result.map = data[1];
          return this.result;
        }
        sync() {
          if (this.error) throw this.error;
          if (this.processed) return this.result;
          this.processed = true;
          if (this.processing) {
            throw this.getAsyncError();
          }
          for (let plugin of this.plugins) {
            let promise = this.runOnRoot(plugin);
            if (isPromise(promise)) {
              throw this.getAsyncError();
            }
          }
          this.prepareVisitors();
          if (this.hasListener) {
            let root = this.result.root;
            while (!root[isClean]) {
              root[isClean] = true;
              this.walkSync(root);
            }
            if (this.listeners.OnceExit) {
              if (root.type === "document") {
                for (let subRoot of root.nodes) {
                  this.visitSync(this.listeners.OnceExit, subRoot);
                }
              } else {
                this.visitSync(this.listeners.OnceExit, root);
              }
            }
          }
          return this.result;
        }
        then(onFulfilled, onRejected) {
          if (true) {
            if (!("from" in this.opts)) {
              warnOnce(
                "Without `from` option PostCSS could generate wrong source map and will not find Browserslist config. Set it to CSS file path or to `undefined` to prevent this warning."
              );
            }
          }
          return this.async().then(onFulfilled, onRejected);
        }
        toString() {
          return this.css;
        }
        visitSync(visitors, node) {
          for (let [plugin, visitor] of visitors) {
            this.result.lastPlugin = plugin;
            let promise;
            try {
              promise = visitor(node, this.helpers);
            } catch (e) {
              throw this.handleError(e, node.proxyOf);
            }
            if (node.type !== "root" && node.type !== "document" && !node.parent) {
              return true;
            }
            if (isPromise(promise)) {
              throw this.getAsyncError();
            }
          }
        }
        visitTick(stack) {
          let visit = stack[stack.length - 1];
          let { node, visitors } = visit;
          if (node.type !== "root" && node.type !== "document" && !node.parent) {
            stack.pop();
            return;
          }
          if (visitors.length > 0 && visit.visitorIndex < visitors.length) {
            let [plugin, visitor] = visitors[visit.visitorIndex];
            visit.visitorIndex += 1;
            if (visit.visitorIndex === visitors.length) {
              visit.visitors = [];
              visit.visitorIndex = 0;
            }
            this.result.lastPlugin = plugin;
            try {
              return visitor(node.toProxy(), this.helpers);
            } catch (e) {
              throw this.handleError(e, node);
            }
          }
          if (visit.iterator !== 0) {
            let iterator = visit.iterator;
            if (visit.descending) {
              visit.descending = false;
              node.indexes[iterator] += 1;
            }
            let child;
            while (child = node.nodes[node.indexes[iterator]]) {
              if (!child[isClean]) {
                child[isClean] = true;
                visit.descending = true;
                stack.push(toStack(child));
                return;
              }
              node.indexes[iterator] += 1;
            }
            visit.iterator = 0;
            delete node.indexes[iterator];
          }
          let events = visit.events;
          while (visit.eventIndex < events.length) {
            let event = events[visit.eventIndex];
            visit.eventIndex += 1;
            if (event === CHILDREN) {
              if (node.nodes && node.nodes.length) {
                node[isClean] = true;
                visit.iterator = node.getIterator();
              }
              return;
            } else if (this.listeners[event]) {
              visit.visitors = this.listeners[event];
              return;
            }
          }
          stack.pop();
        }
        walkSync(node) {
          node[isClean] = true;
          let stack = [{ eventIndex: 0, events: getEvents(node), iterator: 0, node }];
          while (stack.length > 0) {
            let visit = stack[stack.length - 1];
            let visitNode = visit.node;
            if (visit.iterator !== 0) {
              let iterator = visit.iterator;
              if (visit.descending) {
                visit.descending = false;
                visitNode.indexes[iterator] += 1;
              }
              let child;
              let descended = false;
              while (child = visitNode.nodes[visitNode.indexes[iterator]]) {
                if (!child[isClean]) {
                  child[isClean] = true;
                  visit.descending = true;
                  stack.push({
                    eventIndex: 0,
                    events: getEvents(child),
                    iterator: 0,
                    node: child
                  });
                  descended = true;
                  break;
                }
                visitNode.indexes[iterator] += 1;
              }
              if (descended) continue;
              visit.iterator = 0;
              delete visitNode.indexes[iterator];
            }
            if (visit.eventIndex < visit.events.length) {
              let event = visit.events[visit.eventIndex];
              visit.eventIndex += 1;
              if (event === CHILDREN) {
                if (visitNode.nodes && visitNode.nodes.length) {
                  visit.iterator = visitNode.getIterator();
                }
              } else {
                let visitors = this.listeners[event];
                if (visitors) {
                  if (this.visitSync(visitors, visitNode.toProxy())) stack.pop();
                }
              }
              continue;
            }
            stack.pop();
          }
        }
        warnings() {
          return this.sync().warnings();
        }
      };
      LazyResult.registerPostcss = (dependant) => {
        postcss = dependant;
      };
      module.exports = LazyResult;
      LazyResult.default = LazyResult;
      Root.registerLazyResult(LazyResult);
      Document.registerLazyResult(LazyResult);
    }
  });

  // node_modules/postcss/lib/no-work-result.js
  var require_no_work_result = __commonJS({
    "node_modules/postcss/lib/no-work-result.js"(exports, module) {
      "use strict";
      var MapGenerator = require_map_generator();
      var parse = require_parse();
      var Result = require_result();
      var stringify = require_stringify();
      var warnOnce = require_warn_once();
      var NoWorkResult = class {
        get content() {
          return this.result.css;
        }
        get css() {
          return this.result.css;
        }
        get map() {
          return this.result.map;
        }
        get messages() {
          return [];
        }
        get opts() {
          return this.result.opts;
        }
        get processor() {
          return this.result.processor;
        }
        get root() {
          if (this._root) {
            return this._root;
          }
          let root;
          let parser = parse;
          try {
            root = parser(this._css, this._opts);
          } catch (error) {
            this.error = error;
          }
          if (this.error) {
            throw this.error;
          } else {
            this._root = root;
            return root;
          }
        }
        get [Symbol.toStringTag]() {
          return "NoWorkResult";
        }
        constructor(processor, css, opts) {
          css = css.toString();
          this.stringified = false;
          this._processor = processor;
          this._css = css;
          this._opts = opts;
          this._map = void 0;
          let str = stringify;
          this.result = new Result(this._processor, void 0, this._opts);
          this.result.css = css;
          let self2 = this;
          Object.defineProperty(this.result, "root", {
            get() {
              return self2.root;
            }
          });
          let map = new MapGenerator(str, void 0, this._opts, css);
          if (map.isMap()) {
            let [generatedCSS, generatedMap] = map.generate();
            if (generatedCSS) {
              this.result.css = generatedCSS;
            }
            if (generatedMap) {
              this.result.map = generatedMap;
            }
          } else {
            map.clearAnnotation();
            this.result.css = map.css;
          }
          this.result.css = stringify.escapeHTML(this.result.css);
        }
        async() {
          if (this.error) return Promise.reject(this.error);
          return Promise.resolve(this.result);
        }
        catch(onRejected) {
          return this.async().catch(onRejected);
        }
        finally(onFinally) {
          return this.async().finally(onFinally);
        }
        sync() {
          if (this.error) throw this.error;
          return this.result;
        }
        then(onFulfilled, onRejected) {
          if (true) {
            if (!("from" in this._opts)) {
              warnOnce(
                "Without `from` option PostCSS could generate wrong source map and will not find Browserslist config. Set it to CSS file path or to `undefined` to prevent this warning."
              );
            }
          }
          return this.async().then(onFulfilled, onRejected);
        }
        toString() {
          return stringify.escapeHTML(this._css);
        }
        warnings() {
          return [];
        }
      };
      module.exports = NoWorkResult;
      NoWorkResult.default = NoWorkResult;
    }
  });

  // node_modules/postcss/lib/processor.js
  var require_processor = __commonJS({
    "node_modules/postcss/lib/processor.js"(exports, module) {
      "use strict";
      var Document = require_document();
      var LazyResult = require_lazy_result();
      var NoWorkResult = require_no_work_result();
      var Root = require_root();
      var Processor = class {
        constructor(plugins = []) {
          this.version = "8.5.35";
          this.plugins = this.normalize(plugins);
        }
        normalize(plugins) {
          let normalized = [];
          for (let i of plugins) {
            if (i.postcss === true) {
              i = i();
            } else if (i.postcss) {
              i = i.postcss;
            }
            if (typeof i === "object" && Array.isArray(i.plugins)) {
              normalized = normalized.concat(i.plugins);
            } else if (typeof i === "object" && i.postcssPlugin) {
              normalized.push(i);
            } else if (typeof i === "function") {
              normalized.push(i);
            } else if (typeof i === "object" && (i.parse || i.stringify)) {
              if (true) {
                throw new Error(
                  "PostCSS syntaxes cannot be used as plugins. Instead, please use one of the syntax/parser/stringifier options as outlined in your PostCSS runner documentation."
                );
              }
            } else {
              throw new Error(i + " is not a PostCSS plugin");
            }
          }
          return normalized;
        }
        process(css, opts = {}) {
          if (!this.plugins.length && !opts.parser && !opts.stringifier && !opts.syntax) {
            return new NoWorkResult(this, css, opts);
          } else {
            return new LazyResult(this, css, opts);
          }
        }
        use(plugin) {
          this.plugins = this.plugins.concat(this.normalize([plugin]));
          return this;
        }
      };
      module.exports = Processor;
      Processor.default = Processor;
      Root.registerProcessor(Processor);
      Document.registerProcessor(Processor);
    }
  });

  // node_modules/postcss/lib/postcss.js
  var require_postcss = __commonJS({
    "node_modules/postcss/lib/postcss.js"(exports, module) {
      "use strict";
      var AtRule = require_at_rule();
      var Comment = require_comment();
      var Container = require_container();
      var CssSyntaxError = require_css_syntax_error();
      var Declaration = require_declaration();
      var Document = require_document();
      var fromJSON = require_fromJSON();
      var Input = require_input();
      var LazyResult = require_lazy_result();
      var list = require_list();
      var Node = require_node();
      var parse = require_parse();
      var Processor = require_processor();
      var Result = require_result();
      var Root = require_root();
      var Rule = require_rule();
      var stringify = require_stringify();
      var Warning = require_warning();
      function postcss(...plugins) {
        if (plugins.length === 1 && Array.isArray(plugins[0])) {
          plugins = plugins[0];
        }
        return new Processor(plugins);
      }
      postcss.plugin = function plugin(name, initializer) {
        let warningPrinted = false;
        function creator(...args) {
          if (console && console.warn && !warningPrinted) {
            warningPrinted = true;
            console.warn(
              name + ": postcss.plugin was deprecated. Migration guide:\nhttps://evilmartians.com/chronicles/postcss-8-plugin-migration"
            );
            if (process.env.LANG && process.env.LANG.startsWith("zh")) {
              console.warn(
                name + ": \u91CC\u9762 postcss.plugin \u88AB\u5F03\u7528. \u8FC1\u79FB\u6307\u5357:\nhttps://www.w3ctech.com/topic/2226"
              );
            }
          }
          let transformer = initializer(...args);
          transformer.postcssPlugin = name;
          transformer.postcssVersion = new Processor().version;
          return transformer;
        }
        let cache;
        Object.defineProperty(creator, "postcss", {
          get() {
            if (!cache) cache = creator();
            return cache;
          }
        });
        creator.process = function(css, processOpts, pluginOpts) {
          return postcss([creator(pluginOpts)]).process(css, processOpts);
        };
        return creator;
      };
      postcss.stringify = stringify;
      postcss.parse = parse;
      postcss.fromJSON = fromJSON;
      postcss.list = list;
      postcss.comment = (defaults) => new Comment(defaults);
      postcss.atRule = (defaults) => new AtRule(defaults);
      postcss.decl = (defaults) => new Declaration(defaults);
      postcss.rule = (defaults) => new Rule(defaults);
      postcss.root = (defaults) => new Root(defaults);
      postcss.document = (defaults) => new Document(defaults);
      postcss.CssSyntaxError = CssSyntaxError;
      postcss.Declaration = Declaration;
      postcss.Container = Container;
      postcss.Processor = Processor;
      postcss.Document = Document;
      postcss.Comment = Comment;
      postcss.Warning = Warning;
      postcss.AtRule = AtRule;
      postcss.Result = Result;
      postcss.Input = Input;
      postcss.Rule = Rule;
      postcss.Root = Root;
      postcss.Node = Node;
      LazyResult.registerPostcss(postcss);
      module.exports = postcss;
      postcss.default = postcss;
    }
  });

  // node_modules/@marp-team/marpit/lib/helpers/inline_style.js
  var require_inline_style = __commonJS({
    "node_modules/@marp-team/marpit/lib/helpers/inline_style.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = void 0;
      var _postcss = require_postcss();
      var InlineStyle = class _InlineStyle {
        /**
         * Create an InlineStyle instance.
         *
         * @function constructor
         * @param {Object|String|InlineStyle} [initialDecls] The initial declarations.
         */
        constructor(initialDecls) {
          this.decls = {};
          if (initialDecls) {
            if (initialDecls instanceof _InlineStyle || typeof initialDecls === "string") {
              const root = (0, _postcss.parse)(initialDecls.toString(), {
                from: void 0
              });
              root.each((node) => {
                if (node.type === "decl") this.decls[node.prop] = node.value;
              });
            } else {
              this.decls = {
                ...initialDecls
              };
            }
          }
        }
        /**
         * Delete declaration.
         *
         * @param {string} prop A property name of declaration.
         * @returns {InlineStyle} Returns myself for chaining methods.
         */
        delete(prop) {
          delete this.decls[prop];
          return this;
        }
        /**
         * Set declaration.
         *
         * @param {string} prop A property name of declaration.
         * @param {string} value A value of declaration.
         * @returns {InlineStyle} Returns myself for chaining methods.
         */
        set(prop, value) {
          this.decls[prop] = value;
          return this;
        }
        /**
         * Build a string of declarations for the inline style.
         *
         * The unexpected declarations will strip to prevent a style injection.
         */
        toString() {
          let built = "";
          for (const prop of Object.keys(this.decls)) {
            let parsed;
            try {
              parsed = (0, _postcss.parse)(`${prop}:${this.decls[prop]}`, {
                from: void 0
              });
            } catch {
            }
            if (parsed) {
              parsed.each((node) => {
                if (node.type !== "decl" || node.prop !== prop) node.remove();
              });
              built += `${parsed.toString()};`;
            }
          }
          return built;
        }
      };
      exports.default = InlineStyle;
    }
  });

  // node_modules/@marp-team/marpit/lib/helpers/wrap_tokens.js
  var require_wrap_tokens = __commonJS({
    "node_modules/@marp-team/marpit/lib/helpers/wrap_tokens.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = void 0;
      exports.wrapTokens = wrapTokens;
      function wrapTokens(Token, type, container, tokens = []) {
        const {
          tag
        } = container;
        for (const t of tokens) t.level += 1;
        const open = new Token(`${type}_open`, tag, 1);
        const close = new Token(`${type}_close`, tag, -1);
        Object.assign(open, {
          ...container.open || {}
        });
        Object.assign(close, {
          ...container.close || {}
        });
        for (const attr of Object.keys(container)) {
          if (!["open", "close", "tag"].includes(attr) && container[attr] != null) open.attrSet(attr, container[attr]);
        }
        return [open, ...tokens, close];
      }
      var _default = exports.default = wrapTokens;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/background_image/advanced.js
  var require_advanced = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/background_image/advanced.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.advancedBackground = void 0;
      var _inline_style = _interopRequireDefault(require_inline_style());
      var _wrap_tokens = require_wrap_tokens();
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _advancedBackground(md) {
        md.core.ruler.after("marpit_directives_apply", "marpit_advanced_background", (state) => {
          let current;
          const newTokens = [];
          for (const t of state.tokens) {
            if (t.type === "marpit_inline_svg_content_open" && t.meta && t.meta.marpitBackground) {
              current = t;
              const {
                height,
                images,
                open,
                width
              } = t.meta.marpitBackground;
              open.attrSet("data-marpit-advanced-background", "content");
              const direction = t.meta.marpitBackground.direction || "horizontal";
              const splitSide = t.meta.marpitBackground.split;
              if (splitSide) {
                open.attrSet("data-marpit-advanced-background-split", splitSide);
                const splitBgSize = t.meta.marpitBackground.splitSize || "50%";
                t.attrSet("width", `${100 - Number.parseFloat(splitBgSize.slice(0, -1))}%`);
                if (splitSide === "left") t.attrSet("x", splitBgSize);
                const style = new _inline_style.default(open.attrGet("style"));
                style.set("--marpit-advanced-background-split", splitBgSize);
                open.attrSet("style", style.toString());
              }
              newTokens.push(...(0, _wrap_tokens.wrapTokens)(state.Token, "marpit_advanced_background_foreign_object", {
                tag: "foreignObject",
                width,
                height
              }, (0, _wrap_tokens.wrapTokens)(state.Token, "marpit_advanced_background_section", {
                ...open.attrs.reduce((o, [k, v]) => ({
                  ...o,
                  [k]: v
                }), {}),
                tag: "section",
                id: void 0,
                "data-marpit-advanced-background": "background"
              }, (0, _wrap_tokens.wrapTokens)(state.Token, "marpit_advanced_background_image_container", {
                tag: "div",
                "data-marpit-advanced-background-container": true,
                "data-marpit-advanced-background-direction": direction
              }, (() => {
                const imageTokens = [];
                for (const img of images) {
                  const style = new _inline_style.default({
                    "background-image": `url("${img.url}")`
                  });
                  if (img.size) style.set("background-size", img.size);
                  if (img.filter) style.set("filter", img.filter);
                  imageTokens.push(...(0, _wrap_tokens.wrapTokens)(state.Token, "marpit_advanced_background_image", {
                    tag: "figure",
                    style: style.toString(),
                    open: {
                      meta: {
                        marpitBackgroundAlt: img.alt
                      }
                    }
                  }));
                }
                return imageTokens;
              })()))), t);
            } else if (current && t.type === "marpit_inline_svg_content_close") {
              const {
                open,
                height,
                width
              } = current.meta.marpitBackground;
              const style = new _inline_style.default();
              if (open.meta && open.meta.marpitDirectives && open.meta.marpitDirectives.color) style.set("color", open.meta.marpitDirectives.color);
              newTokens.push(t, ...(0, _wrap_tokens.wrapTokens)(state.Token, "marpit_advanced_background_foreign_object", {
                tag: "foreignObject",
                width,
                height,
                "data-marpit-advanced-background": "pseudo"
              }, (0, _wrap_tokens.wrapTokens)(state.Token, "marpit_advanced_pseudo_section", {
                ...open.attrs.reduce((o, [k, v]) => ({
                  ...o,
                  [k]: v
                }), {}),
                tag: "section",
                id: void 0,
                style: style.toString(),
                "data-marpit-advanced-background": "pseudo"
              })));
              current = void 0;
            } else {
              newTokens.push(t);
            }
          }
          state.tokens = newTokens;
        });
        md.renderer.rules.marpit_advanced_background_image_open = (tokens, idx, options, _env, self2) => {
          const token = tokens[idx];
          const open = self2.renderToken(tokens, idx, options);
          if (token.meta?.marpitBackgroundAlt) {
            return `${open}<figcaption>${md.utils.escapeHtml(token.meta.marpitBackgroundAlt)}</figcaption>`;
          }
          return open;
        };
      }
      var advancedBackground = exports.advancedBackground = (0, _plugin.default)(_advancedBackground);
      var _default = exports.default = advancedBackground;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/background_image/apply.js
  var require_apply = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/background_image/apply.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.backgroundImageApply = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _backgroundImageApply(md) {
        md.core.ruler.after("marpit_inline_svg", "marpit_apply_background_image", ({
          inlineMode,
          tokens
        }) => {
          if (inlineMode) return;
          let current = {};
          for (const tb of tokens) {
            if (tb.type === "marpit_slide_open") current.open = tb;
            if (tb.type === "marpit_inline_svg_content_open") current.svgContent = tb;
            if (tb.type === "marpit_slide_close") {
              if (current.images && current.images.length > 0) {
                if (current.svgContent) {
                  current.svgContent.meta = {
                    ...current.svgContent.meta || {},
                    marpitBackground: {
                      direction: current.direction,
                      height: current.svgContent.attrGet("height"),
                      images: current.images,
                      open: current.open,
                      split: current.split,
                      splitSize: current.splitSize,
                      width: current.svgContent.attrGet("width")
                    }
                  };
                } else {
                  const img = current.images[current.images.length - 1];
                  current.open.meta.marpitDirectives = {
                    ...current.open.meta.marpitDirectives || {},
                    backgroundImage: `url("${img.url}")`
                  };
                  if (img.size) current.open.meta.marpitDirectives.backgroundSize = img.size;
                }
              }
              current = {};
            }
            if (current.open && tb.type === "inline") for (const t of tb.children) {
              if (t.type === "image") {
                const {
                  background,
                  backgroundDirection,
                  backgroundSize,
                  backgroundSplit,
                  backgroundSplitSize,
                  color,
                  filter,
                  height,
                  size,
                  url,
                  width,
                  options
                } = t.meta.marpitImage;
                if (background && !url.match(/^\s*$/)) {
                  if (color) {
                    current.open.meta.marpitDirectives = {
                      ...current.open.meta.marpitDirectives || {},
                      backgroundColor: color
                    };
                  } else {
                    let altText = "";
                    for (const opt of options) if (!opt.consumed) altText += opt.leading + opt.content;
                    current.images = [...current.images || [], {
                      filter,
                      height,
                      size: (() => {
                        const s = size || backgroundSize || void 0;
                        return !["contain", "cover"].includes(s) && (width || height) ? `${width || s || "auto"} ${height || s || "auto"}` : s;
                      })(),
                      url,
                      width,
                      alt: altText.trimStart()
                    }];
                  }
                }
                if (backgroundDirection) current.direction = backgroundDirection;
                if (backgroundSplit) current.split = backgroundSplit;
                if (backgroundSplitSize) current.splitSize = backgroundSplitSize;
              }
            }
          }
        });
      }
      var backgroundImageApply = exports.backgroundImageApply = (0, _plugin.default)(_backgroundImageApply);
      var _default = exports.default = backgroundImageApply;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/background_image/parse.js
  var require_parse2 = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/background_image/parse.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.backgroundImageParse = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var bgSizeKeywords = {
        auto: "auto",
        contain: "contain",
        cover: "cover",
        fit: "contain"
      };
      var splitSizeMatcher = /^(left|right)(?::((?:\d*\.)?\d+%))?$/;
      function _backgroundImageParse(md) {
        md.inline.ruler2.after("marpit_parse_image", "marpit_background_image", ({
          tokens
        }) => {
          for (const t of tokens) {
            if (t.type === "image") {
              const {
                marpitImage
              } = t.meta;
              if (marpitImage.options.some((v) => !v.consumed && v.content === "bg")) {
                marpitImage.background = true;
                t.hidden = true;
                for (const opt of marpitImage.options) {
                  if (opt.consumed) continue;
                  let consumed = false;
                  if (opt.content === "bg") consumed = true;
                  if (bgSizeKeywords[opt.content]) {
                    marpitImage.backgroundSize = bgSizeKeywords[opt.content];
                    consumed = true;
                  }
                  const matched = opt.content.match(splitSizeMatcher);
                  if (matched) {
                    const [, splitSide, splitSize] = matched;
                    marpitImage.backgroundSplit = splitSide;
                    marpitImage.backgroundSplitSize = splitSize;
                    consumed = true;
                  }
                  if (opt.content === "vertical" || opt.content === "horizontal") {
                    marpitImage.backgroundDirection = opt.content;
                    consumed = true;
                  }
                  if (consumed) opt.consumed = true;
                }
              }
            }
          }
        });
      }
      var backgroundImageParse = exports.backgroundImageParse = (0, _plugin.default)(_backgroundImageParse);
      var _default = exports.default = backgroundImageParse;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/background_image.js
  var require_background_image = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/background_image.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.backgroundImage = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      var _advanced = _interopRequireDefault(require_advanced());
      var _apply = _interopRequireDefault(require_apply());
      var _parse = _interopRequireDefault(require_parse2());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _backgroundImage(md) {
        (0, _parse.default)(md);
        (0, _apply.default)(md);
        (0, _advanced.default)(md);
      }
      var backgroundImage = exports.backgroundImage = (0, _plugin.default)(_backgroundImage);
      var _default = exports.default = backgroundImage;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/collect.js
  var require_collect = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/collect.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.collect = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _collect(md) {
        const {
          marpit
        } = md;
        md.core.ruler.push("marpit_collect", (state) => {
          if (state.inlineMode) return;
          marpit.lastComments = [];
          marpit.lastSlideTokens = [];
          let currentPage;
          let pageIdx = -1;
          const collectComment = (token) => {
            if (currentPage >= 0 && !(token.meta && token.meta.marpitCommentParsed !== void 0)) marpit.lastComments[currentPage].push(token.content);
          };
          const collectable = () => currentPage >= 0 && marpit.lastSlideTokens[currentPage] !== void 0;
          for (const token of state.tokens) {
            if (token.meta && token.meta.marpitSlideElement === 1) {
              pageIdx += 1;
              currentPage = pageIdx;
              if (marpit.lastSlideTokens[currentPage] === void 0) {
                marpit.lastSlideTokens[currentPage] = [token];
                marpit.lastComments[currentPage] = [];
              }
            } else if (token.meta && token.meta.marpitSlideElement === -1) {
              if (collectable()) marpit.lastSlideTokens[currentPage].push(token);
              currentPage = void 0;
            } else {
              if (collectable()) marpit.lastSlideTokens[currentPage].push(token);
              if (token.type === "marpit_comment") {
                collectComment(token);
              } else if (token.type === "inline") {
                for (const t of token.children) if (t.type === "marpit_comment") collectComment(t);
              }
            }
          }
        });
      }
      var collect = exports.collect = (0, _plugin.default)(_collect);
      var _default = exports.default = collect;
    }
  });

  // node_modules/js-yaml/dist/js-yaml.cjs.js
  var require_js_yaml_cjs = __commonJS({
    "node_modules/js-yaml/dist/js-yaml.cjs.js"(exports) {
      Object.defineProperty(exports, Symbol.toStringTag, { value: "Module" });
      var NOT_RESOLVED = /* @__PURE__ */ Symbol("NOT_RESOLVED");
      function defineScalarTag(tagName, options) {
        var _options$implicit, _options$matchByTagPr, _options$implicitFirs, _options$checkPattern, _options$represent, _options$representTag;
        return {
          tagName,
          nodeKind: "scalar",
          implicit: (_options$implicit = options.implicit) !== null && _options$implicit !== void 0 ? _options$implicit : false,
          matchByTagPrefix: (_options$matchByTagPr = options.matchByTagPrefix) !== null && _options$matchByTagPr !== void 0 ? _options$matchByTagPr : false,
          implicitFirstChars: (_options$implicitFirs = options.implicitFirstChars) !== null && _options$implicitFirs !== void 0 ? _options$implicitFirs : null,
          resolve: options.resolve,
          checkPattern: (_options$checkPattern = options.checkPattern) !== null && _options$checkPattern !== void 0 ? _options$checkPattern : ((source) => options.resolve(source, false, tagName) !== NOT_RESOLVED),
          identify: options.identify,
          represent: (_options$represent = options.represent) !== null && _options$represent !== void 0 ? _options$represent : ((data) => String(data)),
          representTagName: (_options$representTag = options.representTagName) !== null && _options$representTag !== void 0 ? _options$representTag : (() => tagName)
        };
      }
      function defineSequenceTag(tagName, options) {
        var _options$matchByTagPr2, _options$finalize, _options$represent2, _options$representTag2;
        const carrierIsResult = options.finalize === void 0;
        return {
          tagName,
          nodeKind: "sequence",
          implicit: false,
          matchByTagPrefix: (_options$matchByTagPr2 = options.matchByTagPrefix) !== null && _options$matchByTagPr2 !== void 0 ? _options$matchByTagPr2 : false,
          create: options.create,
          addItem: options.addItem,
          finalize: (_options$finalize = options.finalize) !== null && _options$finalize !== void 0 ? _options$finalize : ((carrier) => carrier),
          carrierIsResult,
          identify: options.identify,
          represent: (_options$represent2 = options.represent) !== null && _options$represent2 !== void 0 ? _options$represent2 : ((data) => data),
          representTagName: (_options$representTag2 = options.representTagName) !== null && _options$representTag2 !== void 0 ? _options$representTag2 : (() => tagName)
        };
      }
      function defineMappingTag(tagName, options) {
        var _options$matchByTagPr3, _options$finalize2, _options$represent3, _options$representTag3;
        const carrierIsResult = options.finalize === void 0;
        return {
          tagName,
          nodeKind: "mapping",
          implicit: false,
          matchByTagPrefix: (_options$matchByTagPr3 = options.matchByTagPrefix) !== null && _options$matchByTagPr3 !== void 0 ? _options$matchByTagPr3 : false,
          create: options.create,
          addPair: options.addPair,
          has: options.has,
          keys: options.keys,
          get: options.get,
          finalize: (_options$finalize2 = options.finalize) !== null && _options$finalize2 !== void 0 ? _options$finalize2 : ((carrier) => carrier),
          carrierIsResult,
          identify: options.identify,
          represent: (_options$represent3 = options.represent) !== null && _options$represent3 !== void 0 ? _options$represent3 : ((data) => data),
          representTagName: (_options$representTag3 = options.representTagName) !== null && _options$representTag3 !== void 0 ? _options$representTag3 : (() => tagName)
        };
      }
      var strTag = defineScalarTag("tag:yaml.org,2002:str", {
        resolve: (source) => source,
        identify: (data) => typeof data === "string"
      });
      var NULL_VALUES$1 = [
        "",
        "~",
        "null",
        "Null",
        "NULL"
      ];
      var nullCoreTag = defineScalarTag("tag:yaml.org,2002:null", {
        implicit: true,
        implicitFirstChars: [
          "",
          "~",
          "n",
          "N"
        ],
        resolve: (source) => {
          if (NULL_VALUES$1.indexOf(source) !== -1) return null;
          return NOT_RESOLVED;
        },
        identify: (object) => object === null,
        represent: () => "null"
      });
      var nullJsonTag = defineScalarTag("tag:yaml.org,2002:null", {
        implicit: true,
        implicitFirstChars: ["n"],
        resolve: (source, isExplicit) => {
          if (source === "null" || isExplicit && source === "") return null;
          return NOT_RESOLVED;
        },
        identify: (object) => object === null,
        represent: () => "null"
      });
      var NULL_VALUES = [
        "",
        "~",
        "null",
        "Null",
        "NULL"
      ];
      var nullYaml11Tag = defineScalarTag("tag:yaml.org,2002:null", {
        implicit: true,
        implicitFirstChars: [
          "",
          "~",
          "n",
          "N"
        ],
        resolve: (source) => {
          if (NULL_VALUES.indexOf(source) !== -1) return null;
          return NOT_RESOLVED;
        },
        identify: (object) => object === null,
        represent: () => "null"
      });
      var TRUE_VALUES$2 = [
        "true",
        "True",
        "TRUE"
      ];
      var FALSE_VALUES$2 = [
        "false",
        "False",
        "FALSE"
      ];
      var boolCoreTag = defineScalarTag("tag:yaml.org,2002:bool", {
        implicit: true,
        implicitFirstChars: [
          "t",
          "T",
          "f",
          "F"
        ],
        resolve: (source) => {
          if (TRUE_VALUES$2.indexOf(source) !== -1) return true;
          if (FALSE_VALUES$2.indexOf(source) !== -1) return false;
          return NOT_RESOLVED;
        },
        identify: (object) => Object.prototype.toString.call(object) === "[object Boolean]",
        represent: (object) => object ? "true" : "false"
      });
      var TRUE_VALUES$1 = ["true"];
      var FALSE_VALUES$1 = ["false"];
      var boolJsonTag = defineScalarTag("tag:yaml.org,2002:bool", {
        implicit: true,
        implicitFirstChars: ["t", "f"],
        resolve: (source) => {
          if (TRUE_VALUES$1.indexOf(source) !== -1) return true;
          if (FALSE_VALUES$1.indexOf(source) !== -1) return false;
          return NOT_RESOLVED;
        },
        identify: (object) => Object.prototype.toString.call(object) === "[object Boolean]",
        represent: (object) => object ? "true" : "false"
      });
      var TRUE_VALUES = [
        "true",
        "True",
        "TRUE",
        "y",
        "Y",
        "yes",
        "Yes",
        "YES",
        "on",
        "On",
        "ON"
      ];
      var FALSE_VALUES = [
        "false",
        "False",
        "FALSE",
        "n",
        "N",
        "no",
        "No",
        "NO",
        "off",
        "Off",
        "OFF"
      ];
      var boolYaml11Tag = defineScalarTag("tag:yaml.org,2002:bool", {
        implicit: true,
        implicitFirstChars: [
          "y",
          "Y",
          "n",
          "N",
          "t",
          "T",
          "f",
          "F",
          "o",
          "O"
        ],
        resolve: (source) => {
          if (TRUE_VALUES.indexOf(source) !== -1) return true;
          if (FALSE_VALUES.indexOf(source) !== -1) return false;
          return NOT_RESOLVED;
        },
        identify: (object) => Object.prototype.toString.call(object) === "[object Boolean]",
        represent: (object) => object ? "true" : "false"
      });
      var YAML_INTEGER_IMPLICIT_PATTERN$1 = /* @__PURE__ */ new RegExp("^(?:0o[0-7]+|0x[0-9a-fA-F]+|[-+]?[0-9]+)$");
      var YAML_INTEGER_EXPLICIT_PATTERN$1 = /* @__PURE__ */ new RegExp("^(?:[-+]?0b[0-1]+|[-+]?0o[0-7]+|[-+]?0x[0-9a-fA-F]+|[-+]?[0-9]+)$");
      function parseYamlInteger$2(source) {
        let value = source;
        let sign = 1;
        if (value[0] === "-" || value[0] === "+") {
          if (value[0] === "-") sign = -1;
          value = value.slice(1);
        }
        if (value.startsWith("0b")) return sign * parseInt(value.slice(2), 2);
        if (value.startsWith("0o")) return sign * parseInt(value.slice(2), 8);
        if (value.startsWith("0x")) return sign * parseInt(value.slice(2), 16);
        return sign * parseInt(value, 10);
      }
      function checkYamlInteger$2(source) {
        return YAML_INTEGER_IMPLICIT_PATTERN$1.test(source);
      }
      function resolveYamlInteger$2(source, isExplicit) {
        if (isExplicit) {
          if (!YAML_INTEGER_EXPLICIT_PATTERN$1.test(source)) return NOT_RESOLVED;
        } else if (!checkYamlInteger$2(source)) return NOT_RESOLVED;
        const result = parseYamlInteger$2(source);
        return Number.isFinite(result) ? result : NOT_RESOLVED;
      }
      var intCoreTag = defineScalarTag("tag:yaml.org,2002:int", {
        implicit: true,
        implicitFirstChars: [
          "-",
          "+",
          ..."0123456789"
        ],
        resolve: resolveYamlInteger$2,
        checkPattern: checkYamlInteger$2,
        identify: (object) => Number.isInteger(object) && !Object.is(object, -0) && object.toString(10).indexOf("e") < 0,
        represent: (object) => object.toString(10)
      });
      var YAML_INTEGER_IMPLICIT_PATTERN = /* @__PURE__ */ new RegExp("^-?(?:0|[1-9][0-9]*)$");
      var YAML_INTEGER_EXPLICIT_PATTERN = /* @__PURE__ */ new RegExp("^(?:[-+]?0b[0-1]+|[-+]?0o[0-7]+|[-+]?0x[0-9a-fA-F]+|[-+]?[0-9]+)$");
      function parseYamlInteger$1(source) {
        let value = source;
        let sign = 1;
        if (value[0] === "-" || value[0] === "+") {
          if (value[0] === "-") sign = -1;
          value = value.slice(1);
        }
        if (value.startsWith("0b")) return sign * parseInt(value.slice(2), 2);
        if (value.startsWith("0o")) return sign * parseInt(value.slice(2), 8);
        if (value.startsWith("0x")) return sign * parseInt(value.slice(2), 16);
        return sign * parseInt(value, 10);
      }
      function checkYamlInteger$1(source) {
        return YAML_INTEGER_IMPLICIT_PATTERN.test(source);
      }
      function resolveYamlInteger$1(source, isExplicit) {
        if (isExplicit) {
          if (!YAML_INTEGER_EXPLICIT_PATTERN.test(source)) return NOT_RESOLVED;
        } else if (!checkYamlInteger$1(source)) return NOT_RESOLVED;
        const result = parseYamlInteger$1(source);
        return Number.isFinite(result) ? result : NOT_RESOLVED;
      }
      var intJsonTag = defineScalarTag("tag:yaml.org,2002:int", {
        implicit: true,
        implicitFirstChars: ["-", ..."0123456789"],
        resolve: resolveYamlInteger$1,
        checkPattern: checkYamlInteger$1,
        identify: (object) => Number.isInteger(object) && !Object.is(object, -0) && object.toString(10).indexOf("e") < 0,
        represent: (object) => object.toString(10)
      });
      var YAML_INTEGER_PATTERN = /* @__PURE__ */ new RegExp("^(?:[-+]?0b[0-1_]+|[-+]?0[0-7_]+|[-+]?0x[0-9a-fA-F_]+|[-+]?[0-9][0-9_]*(?::[0-5]?[0-9])+|[-+]?(?:0|[1-9][0-9_]*))$");
      function parseYamlInteger(source) {
        let value = source.replace(/_/g, "");
        let sign = 1;
        if (value[0] === "-" || value[0] === "+") {
          if (value[0] === "-") sign = -1;
          value = value.slice(1);
        }
        if (value.startsWith("0b")) return sign * parseInt(value.slice(2), 2);
        if (value.startsWith("0x")) return sign * parseInt(value.slice(2), 16);
        if (value.includes(":")) {
          let result = 0;
          for (const part of value.split(":")) result = result * 60 + Number(part);
          return sign * result;
        }
        if (value !== "0" && value[0] === "0") return sign * parseInt(value, 8);
        return sign * parseInt(value, 10);
      }
      function checkYamlInteger(source) {
        return YAML_INTEGER_PATTERN.test(source);
      }
      function resolveYamlInteger(source) {
        if (!checkYamlInteger(source)) return NOT_RESOLVED;
        const result = parseYamlInteger(source);
        return Number.isFinite(result) ? result : NOT_RESOLVED;
      }
      var intYaml11Tag = defineScalarTag("tag:yaml.org,2002:int", {
        implicit: true,
        implicitFirstChars: [
          "-",
          "+",
          ..."0123456789"
        ],
        resolve: resolveYamlInteger,
        checkPattern: checkYamlInteger,
        identify: (object) => Number.isInteger(object) && !Object.is(object, -0) && object.toString(10).indexOf("e") < 0,
        represent: (object) => object.toString(10)
      });
      var YAML_FLOAT_PATTERN$1 = /* @__PURE__ */ new RegExp("^(?:[-+]?[0-9]+(?:\\.[0-9]*)?(?:[eE][-+]?[0-9]+)?|[-+]?\\.[0-9]+(?:[eE][-+]?[0-9]+)?|[-+]?\\.(?:inf|Inf|INF)|\\.(?:nan|NaN|NAN))$");
      var YAML_FLOAT_SPECIAL_PATTERN$1 = /* @__PURE__ */ new RegExp("^(?:[-+]?\\.(?:inf|Inf|INF)|\\.(?:nan|NaN|NAN))$");
      function checkYamlFloat$2(source) {
        return YAML_FLOAT_PATTERN$1.test(source);
      }
      function resolveYamlFloat$2(source) {
        if (!checkYamlFloat$2(source)) return NOT_RESOLVED;
        let value = source.toLowerCase();
        const sign = value[0] === "-" ? -1 : 1;
        if ("+-".includes(value[0])) value = value.slice(1);
        if (value === ".inf") return sign === 1 ? Number.POSITIVE_INFINITY : Number.NEGATIVE_INFINITY;
        if (value === ".nan") return NaN;
        const result = sign * parseFloat(value);
        if (Number.isFinite(result) || YAML_FLOAT_SPECIAL_PATTERN$1.test(source)) return result;
        return NOT_RESOLVED;
      }
      function representYamlFloat$2(object) {
        if (isNaN(object)) return ".nan";
        if (object === Number.POSITIVE_INFINITY) return ".inf";
        if (object === Number.NEGATIVE_INFINITY) return "-.inf";
        if (Object.is(object, -0)) return "-0.0";
        const result = object.toString(10);
        return /^[-+]?[0-9]+e/.test(result) ? result.replace("e", ".e") : result;
      }
      var floatCoreTag = defineScalarTag("tag:yaml.org,2002:float", {
        implicit: true,
        implicitFirstChars: [
          "-",
          "+",
          ".",
          ..."0123456789"
        ],
        resolve: resolveYamlFloat$2,
        checkPattern: checkYamlFloat$2,
        identify: (object) => typeof object === "number" && (!Number.isInteger(object) || Object.is(object, -0) || object.toString(10).indexOf("e") >= 0),
        represent: representYamlFloat$2
      });
      var YAML_FLOAT_IMPLICIT_PATTERN = /* @__PURE__ */ new RegExp("^-?(?:0|[1-9][0-9]*)(?:\\.[0-9]*)?(?:[eE][-+]?[0-9]+)?$");
      var YAML_FLOAT_EXPLICIT_PATTERN = /* @__PURE__ */ new RegExp("^(?:[-+]?[0-9]+(?:\\.[0-9]*)?(?:[eE][-+]?[0-9]+)?|[-+]?\\.[0-9]+(?:[eE][-+]?[0-9]+)?|[-+]?\\.(?:inf|Inf|INF)|\\.(?:nan|NaN|NAN))$");
      function checkYamlFloat$1(source) {
        return YAML_FLOAT_IMPLICIT_PATTERN.test(source);
      }
      function resolveYamlFloat$1(source, isExplicit) {
        if (isExplicit) {
          if (!YAML_FLOAT_EXPLICIT_PATTERN.test(source)) return NOT_RESOLVED;
          let value = source.toLowerCase();
          const sign = value[0] === "-" ? -1 : 1;
          if ("+-".includes(value[0])) value = value.slice(1);
          if (value === ".inf") return sign === 1 ? Number.POSITIVE_INFINITY : Number.NEGATIVE_INFINITY;
          if (value === ".nan") return NaN;
          const result2 = sign * parseFloat(value);
          return Number.isFinite(result2) ? result2 : NOT_RESOLVED;
        }
        if (!checkYamlFloat$1(source)) return NOT_RESOLVED;
        const result = Number(source);
        if (Number.isFinite(result)) return result;
        return NOT_RESOLVED;
      }
      function representYamlFloat$1(object) {
        if (isNaN(object)) return ".nan";
        if (object === Number.POSITIVE_INFINITY) return ".inf";
        if (object === Number.NEGATIVE_INFINITY) return "-.inf";
        if (Object.is(object, -0)) return "-0.0";
        const result = object.toString(10);
        return /^[-+]?[0-9]+e/.test(result) ? result.replace("e", ".e") : result;
      }
      var floatJsonTag = defineScalarTag("tag:yaml.org,2002:float", {
        implicit: true,
        implicitFirstChars: ["-", ..."0123456789"],
        resolve: resolveYamlFloat$1,
        checkPattern: checkYamlFloat$1,
        identify: (object) => typeof object === "number" && (!Number.isInteger(object) || Object.is(object, -0) || object.toString(10).indexOf("e") >= 0),
        represent: representYamlFloat$1
      });
      var YAML_FLOAT_PATTERN = /* @__PURE__ */ new RegExp("^(?:[-+]?(?:(?:[0-9][0-9_]*)?\\.[0-9_]*)(?:[eE][-+][0-9]+)?|[-+]?[0-9][0-9_]*(?::[0-5]?[0-9])+\\.[0-9_]*|[-+]?\\.(?:inf|Inf|INF)|\\.(?:nan|NaN|NAN))$");
      var YAML_FLOAT_SPECIAL_PATTERN = /* @__PURE__ */ new RegExp("^(?:[-+]?\\.(?:inf|Inf|INF)|\\.(?:nan|NaN|NAN))$");
      function checkYamlFloat(source) {
        return YAML_FLOAT_PATTERN.test(source);
      }
      function resolveYamlFloat(source) {
        if (!checkYamlFloat(source)) return NOT_RESOLVED;
        let value = source.toLowerCase().replace(/_/g, "");
        const sign = value[0] === "-" ? -1 : 1;
        if ("+-".includes(value[0])) value = value.slice(1);
        if (value === ".inf") return sign === 1 ? Number.POSITIVE_INFINITY : Number.NEGATIVE_INFINITY;
        if (value === ".nan") return NaN;
        let result = 0;
        if (value.includes(":")) {
          for (const part of value.split(":")) result = result * 60 + Number(part);
          result *= sign;
        } else result = sign * parseFloat(value);
        if (Number.isFinite(result) || YAML_FLOAT_SPECIAL_PATTERN.test(source)) return result;
        return NOT_RESOLVED;
      }
      function representYamlFloat(object) {
        if (isNaN(object)) return ".nan";
        if (object === Number.POSITIVE_INFINITY) return ".inf";
        if (object === Number.NEGATIVE_INFINITY) return "-.inf";
        if (Object.is(object, -0)) return "-0.0";
        const result = object.toString(10);
        return /^[-+]?[0-9]+e/.test(result) ? result.replace("e", ".e") : result;
      }
      var floatYaml11Tag = defineScalarTag("tag:yaml.org,2002:float", {
        implicit: true,
        implicitFirstChars: [
          "-",
          "+",
          ".",
          ..."0123456789"
        ],
        resolve: resolveYamlFloat,
        checkPattern: checkYamlFloat,
        identify: (object) => typeof object === "number" && (!Number.isInteger(object) || Object.is(object, -0) || object.toString(10).indexOf("e") >= 0),
        represent: representYamlFloat
      });
      var mergeTag = defineScalarTag("tag:yaml.org,2002:merge", {
        implicit: true,
        implicitFirstChars: ["<"],
        resolve: (source, isExplicit) => {
          if (source === "<<" || isExplicit && source === "") return "<<";
          return NOT_RESOLVED;
        },
        identify: () => false
      });
      var BASE64_PATTERN = /^[A-Za-z0-9+/]*={0,2}$/;
      function resolveYamlBinary(source) {
        const input = source.replace(/\s/g, "");
        if (input.length % 4 !== 0 || !BASE64_PATTERN.test(input)) return NOT_RESOLVED;
        const binary = atob(input);
        const result = new Uint8Array(binary.length);
        for (let index = 0; index < binary.length; index++) result[index] = binary.charCodeAt(index);
        return result;
      }
      function representYamlBinary(object) {
        let binary = "";
        for (let index = 0; index < object.length; index++) binary += String.fromCharCode(object[index]);
        return btoa(binary);
      }
      var binaryTag = defineScalarTag("tag:yaml.org,2002:binary", {
        resolve: resolveYamlBinary,
        identify: (object) => Object.prototype.toString.call(object) === "[object Uint8Array]",
        represent: representYamlBinary
      });
      var YAML_DATE_REGEXP = /* @__PURE__ */ new RegExp("^([0-9][0-9][0-9][0-9])-([0-9][0-9])-([0-9][0-9])$");
      var YAML_TIMESTAMP_REGEXP = /* @__PURE__ */ new RegExp("^([0-9][0-9][0-9][0-9])-([0-9][0-9]?)-([0-9][0-9]?)(?:[Tt]|[ \\t]+)([0-9][0-9]?):([0-9][0-9]):([0-9][0-9])(?:\\.([0-9]*))?(?:[ \\t]*(Z|([-+])([0-9][0-9]?)(?::([0-9][0-9]))?))?$");
      function makeUtcDate(year, month, day, hour = 0, minute = 0, second = 0, fraction = 0) {
        const date = new Date(Date.UTC(year, month, day, hour, minute, second, fraction));
        date.setUTCFullYear(year, month, day);
        return date;
      }
      function checkYamlTimestamp(source) {
        return YAML_DATE_REGEXP.test(source) || YAML_TIMESTAMP_REGEXP.test(source);
      }
      function resolveYamlTimestamp(source) {
        let match = YAML_DATE_REGEXP.exec(source);
        if (match === null) match = YAML_TIMESTAMP_REGEXP.exec(source);
        if (match === null) return NOT_RESOLVED;
        const year = +match[1];
        const month = +match[2] - 1;
        const day = +match[3];
        if (!match[4]) {
          const date2 = makeUtcDate(year, month, day);
          if (date2.getUTCFullYear() !== year || date2.getUTCMonth() !== month || date2.getUTCDate() !== day) return NOT_RESOLVED;
          return date2;
        }
        const hour = +match[4];
        const minute = +match[5];
        const second = +match[6];
        let fraction = 0;
        if (hour > 23 || minute > 59 || second > 59) return NOT_RESOLVED;
        if (match[7]) {
          let value = match[7].slice(0, 3);
          while (value.length < 3) value += "0";
          fraction = +value;
        }
        const date = makeUtcDate(year, month, day, hour, minute, second, fraction);
        if (date.getUTCFullYear() !== year || date.getUTCMonth() !== month || date.getUTCDate() !== day) return NOT_RESOLVED;
        if (match[9]) {
          const offsetHour = +match[10];
          const offsetMinute = +(match[11] || 0);
          if (offsetHour > 23 || offsetMinute > 59) return NOT_RESOLVED;
          const offset = (offsetHour * 60 + offsetMinute) * 6e4;
          date.setTime(date.getTime() - (match[9] === "-" ? -offset : offset));
        }
        return date;
      }
      var timestampTag = defineScalarTag("tag:yaml.org,2002:timestamp", {
        implicit: true,
        implicitFirstChars: [..."0123456789"],
        resolve: resolveYamlTimestamp,
        checkPattern: checkYamlTimestamp,
        identify: (object) => {
          if (!(object instanceof Date)) return false;
          const year = object.getUTCFullYear();
          return year >= 0 && year <= 9999;
        },
        represent: (object) => object.toISOString()
      });
      var seqTag = defineSequenceTag("tag:yaml.org,2002:seq", {
        create: () => [],
        addItem: (container, item) => {
          container.push(item);
        },
        identify: Array.isArray
      });
      function isPlainObject(data) {
        if (data === null || typeof data !== "object" || Array.isArray(data)) return false;
        const prototype = Object.getPrototypeOf(data);
        return prototype === null || prototype === Object.prototype;
      }
      function pick(object, keys) {
        const result = {};
        for (const key of keys) if (object[key] !== void 0) result[key] = object[key];
        return result;
      }
      var omapTag = defineSequenceTag("tag:yaml.org,2002:omap", {
        create: () => ({
          list: [],
          seen: /* @__PURE__ */ new Set()
        }),
        addItem: (carrier, item) => {
          let key;
          if (item instanceof Map) {
            if (item.size !== 1) return "cannot resolve an ordered map item";
            key = item.keys().next().value;
          } else if (isPlainObject(item)) {
            const itemKeys = Object.keys(item);
            if (itemKeys.length !== 1) return "cannot resolve an ordered map item";
            key = itemKeys[0];
          } else return "cannot resolve an ordered map item";
          if (carrier.seen.has(key)) return "duplicate key in ordered map";
          carrier.seen.add(key);
          carrier.list.push(item);
          return "";
        },
        finalize: (carrier) => carrier.list,
        identify: () => false
      });
      var pairsTag = defineSequenceTag("tag:yaml.org,2002:pairs", {
        create: () => [],
        addItem: (container, item) => {
          if (item instanceof Map) {
            if (item.size !== 1) return "cannot resolve a pairs item";
            container.push(item.entries().next().value);
            return "";
          }
          if (Object.prototype.toString.call(item) !== "[object Object]") return "cannot resolve a pairs item";
          const object = item;
          const keys = Object.keys(object);
          if (keys.length !== 1) return "cannot resolve a pairs item";
          container.push([keys[0], object[keys[0]]]);
          return "";
        },
        identify: () => false
      });
      var mapTag = defineMappingTag("tag:yaml.org,2002:map", {
        create: () => ({}),
        identify: isPlainObject,
        represent: (o) => {
          const map = /* @__PURE__ */ new Map();
          for (const key of Object.keys(o)) map.set(key, o[key]);
          return map;
        },
        addPair: (container, key, value) => {
          if (key !== null && typeof key === "object") return "object-based map does not support complex keys";
          const normalizedKey = String(key);
          if (normalizedKey === "__proto__") Object.defineProperty(container, normalizedKey, {
            value,
            enumerable: true,
            configurable: true,
            writable: true
          });
          else container[normalizedKey] = value;
          return "";
        },
        has: (container, key) => {
          if (key !== null && typeof key === "object") return false;
          return Object.prototype.hasOwnProperty.call(container, String(key));
        },
        keys: (container) => Object.keys(container),
        get: (container, key) => {
          const normalizedKey = String(key);
          if (!Object.prototype.hasOwnProperty.call(container, normalizedKey)) return null;
          return container[normalizedKey];
        }
      });
      var setTag = defineMappingTag("tag:yaml.org,2002:set", {
        create: () => /* @__PURE__ */ new Set(),
        identify: (data) => data instanceof Set,
        represent: (data) => {
          const map = /* @__PURE__ */ new Map();
          for (const key of data) map.set(key, null);
          return map;
        },
        addPair: (container, key, value) => {
          if (value !== null) return "cannot resolve a set item";
          container.add(key);
          return "";
        },
        has: (container, key) => container.has(key),
        keys: (container) => container.keys(),
        get: () => null
      });
      function _typeof(o) {
        "@babel/helpers - typeof";
        return _typeof = "function" == typeof Symbol && "symbol" == typeof Symbol.iterator ? function(o2) {
          return typeof o2;
        } : function(o2) {
          return o2 && "function" == typeof Symbol && o2.constructor === Symbol && o2 !== Symbol.prototype ? "symbol" : typeof o2;
        }, _typeof(o);
      }
      function toPrimitive(t, r) {
        if ("object" != _typeof(t) || !t) return t;
        var e = t[Symbol.toPrimitive];
        if (void 0 !== e) {
          var i = e.call(t, r || "default");
          if ("object" != _typeof(i)) return i;
          throw new TypeError("@@toPrimitive must return a primitive value.");
        }
        return ("string" === r ? String : Number)(t);
      }
      function toPropertyKey(t) {
        var i = toPrimitive(t, "string");
        return "symbol" == _typeof(i) ? i : i + "";
      }
      function _defineProperty(e, r, t) {
        return (r = toPropertyKey(r)) in e ? Object.defineProperty(e, r, {
          value: t,
          enumerable: true,
          configurable: true,
          writable: true
        }) : e[r] = t, e;
      }
      function ownKeys(e, r) {
        var t = Object.keys(e);
        if (Object.getOwnPropertySymbols) {
          var o = Object.getOwnPropertySymbols(e);
          r && (o = o.filter(function(r2) {
            return Object.getOwnPropertyDescriptor(e, r2).enumerable;
          })), t.push.apply(t, o);
        }
        return t;
      }
      function _objectSpread2(e) {
        for (var r = 1; r < arguments.length; r++) {
          var t = null != arguments[r] ? arguments[r] : {};
          r % 2 ? ownKeys(Object(t), true).forEach(function(r2) {
            _defineProperty(e, r2, t[r2]);
          }) : Object.getOwnPropertyDescriptors ? Object.defineProperties(e, Object.getOwnPropertyDescriptors(t)) : ownKeys(Object(t)).forEach(function(r2) {
            Object.defineProperty(e, r2, Object.getOwnPropertyDescriptor(t, r2));
          });
        }
        return e;
      }
      function createTagDefinitionMap() {
        return {
          scalar: /* @__PURE__ */ Object.create(null),
          sequence: /* @__PURE__ */ Object.create(null),
          mapping: /* @__PURE__ */ Object.create(null)
        };
      }
      function createTagDefinitionListMap() {
        return {
          scalar: [],
          sequence: [],
          mapping: []
        };
      }
      function compileTags(tags) {
        const result = [];
        for (const tag of tags) {
          let index = result.length;
          for (let previousIndex = 0; previousIndex < result.length; previousIndex++) {
            const previous = result[previousIndex];
            if (previous.nodeKind === tag.nodeKind && previous.tagName === tag.tagName && previous.matchByTagPrefix === tag.matchByTagPrefix) {
              index = previousIndex;
              break;
            }
          }
          result[index] = tag;
        }
        return result;
      }
      var Schema = class Schema2 {
        constructor(tags) {
          _defineProperty(this, "tags", void 0);
          _defineProperty(
            this,
            /** @internal */
            "implicitScalarTags",
            void 0
          );
          _defineProperty(
            this,
            /**
            * Dispatch implicit scalar resolvers by `source.charAt(0)`. Each bucket holds
            * the resolvers that may match that key, in schema order; a key absent from
            * the map uses
            * {@link Schema.implicitScalarAnyFirstChar}
            * (resolvers that declared no first-char constraint, so they apply to any
            * first character).
            */
            "implicitScalarByFirstChar",
            void 0
          );
          _defineProperty(this, "implicitScalarAnyFirstChar", void 0);
          _defineProperty(
            this,
            /**
            * The default scalar tag (`!!str`), resolved once so the composer's fallback
            * for unresolved plain scalars avoids a keyed lookup per scalar.
            *
            * @internal
            */
            "defaultScalarTag",
            void 0
          );
          _defineProperty(
            this,
            /**
            * The default container tags (`!!seq` / `!!map`), used by the dumper: when a
            * value is identified by its default tag, the tag is implicit and not
            * printed. Undefined if the schema does not define them (then such values
            * can't be dumped).
            *
            * @internal
            */
            "defaultSequenceTag",
            void 0
          );
          _defineProperty(
            this,
            /** @internal */
            "defaultMappingTag",
            void 0
          );
          _defineProperty(this, "exact", void 0);
          _defineProperty(this, "prefix", void 0);
          const compiledTags = compileTags(tags);
          const implicitScalarTags = [];
          const exact = createTagDefinitionMap();
          const prefix = createTagDefinitionListMap();
          for (const tag of compiledTags) {
            if (tag.nodeKind === "scalar" && tag.implicit) {
              if (tag.matchByTagPrefix) throw new Error("Implicit scalar tags cannot match by tag prefix");
              implicitScalarTags.push(tag);
            }
            switch (tag.nodeKind) {
              case "scalar":
                if (tag.matchByTagPrefix) prefix.scalar.push(tag);
                else exact.scalar[tag.tagName] = tag;
                break;
              case "sequence":
                if (tag.matchByTagPrefix) prefix.sequence.push(tag);
                else exact.sequence[tag.tagName] = tag;
                break;
              case "mapping":
                if (tag.matchByTagPrefix) prefix.mapping.push(tag);
                else exact.mapping[tag.tagName] = tag;
            }
          }
          const implicitScalarAnyFirstChar = implicitScalarTags.filter((tag) => tag.implicitFirstChars === null);
          const keys = /* @__PURE__ */ new Set();
          for (const tag of implicitScalarTags) if (tag.implicitFirstChars !== null) for (const key of tag.implicitFirstChars) keys.add(key);
          const implicitScalarByFirstChar = /* @__PURE__ */ new Map();
          for (const key of keys) implicitScalarByFirstChar.set(key, implicitScalarTags.filter((tag) => tag.implicitFirstChars === null || tag.implicitFirstChars.indexOf(key) !== -1));
          const defaultScalarTag = exact.scalar["tag:yaml.org,2002:str"];
          if (!defaultScalarTag) throw new Error("schema does not define the default scalar tag (tag:yaml.org,2002:str)");
          this.tags = compiledTags;
          this.implicitScalarTags = implicitScalarTags;
          this.implicitScalarByFirstChar = implicitScalarByFirstChar;
          this.implicitScalarAnyFirstChar = implicitScalarAnyFirstChar;
          this.defaultScalarTag = defaultScalarTag;
          this.defaultSequenceTag = exact.sequence["tag:yaml.org,2002:seq"];
          this.defaultMappingTag = exact.mapping["tag:yaml.org,2002:map"];
          this.exact = exact;
          this.prefix = prefix;
        }
        /** @internal */
        lookupScalarTag(tagName) {
          const exactTag = this.exact.scalar[tagName];
          if (exactTag) return exactTag;
          for (const tag of this.prefix.scalar) if (tagName.startsWith(tag.tagName)) return tag;
        }
        /** @internal */
        lookupSequenceTag(tagName) {
          const exactTag = this.exact.sequence[tagName];
          if (exactTag) return exactTag;
          for (const tag of this.prefix.sequence) if (tagName.startsWith(tag.tagName)) return tag;
        }
        /** @internal */
        lookupMappingTag(tagName) {
          const exactTag = this.exact.mapping[tagName];
          if (exactTag) return exactTag;
          for (const tag of this.prefix.mapping) if (tagName.startsWith(tag.tagName)) return tag;
        }
        /** @internal */
        resolveImplicitScalarTag(source) {
          var _this$implicitScalarB;
          const candidates = (_this$implicitScalarB = this.implicitScalarByFirstChar.get(source.charAt(0))) !== null && _this$implicitScalarB !== void 0 ? _this$implicitScalarB : this.implicitScalarAnyFirstChar;
          for (const tag2 of candidates) {
            const value = tag2.resolve(source, false, tag2.tagName);
            if (value !== NOT_RESOLVED) return {
              value,
              tag: tag2
            };
          }
          const tag = this.defaultScalarTag;
          return {
            value: tag.resolve(source, false, tag.tagName),
            tag
          };
        }
        /** @internal */
        checkImplicitScalarTag(source) {
          var _this$implicitScalarB2;
          const candidates = (_this$implicitScalarB2 = this.implicitScalarByFirstChar.get(source.charAt(0))) !== null && _this$implicitScalarB2 !== void 0 ? _this$implicitScalarB2 : this.implicitScalarAnyFirstChar;
          for (const tag of candidates) if (tag.checkPattern(source)) return tag;
          return this.defaultScalarTag;
        }
        /**
        * Creates a new schema with the specified tags added. If a tag already
        * exists, it is replaced by the specified tag.
        *
        * @example
        *
        * ```javascript
        * import { CORE_SCHEMA, mergeTag, realMapTag } from 'js-yaml'
        *
        * const schema = CORE_SCHEMA.withTags(mergeTag, realMapTag)
        * ```
        */
        withTags(...tags) {
          let flatTags = [];
          for (const tag of tags) flatTags = flatTags.concat(tag);
          return new Schema2([...this.tags, ...flatTags]);
        }
      };
      var FAILSAFE_SCHEMA = new Schema([
        strTag,
        seqTag,
        mapTag
      ]);
      var JSON_SCHEMA = new Schema([
        ...FAILSAFE_SCHEMA.tags,
        nullJsonTag,
        boolJsonTag,
        intJsonTag,
        floatJsonTag
      ]);
      var CORE_SCHEMA = new Schema([
        ...FAILSAFE_SCHEMA.tags,
        nullCoreTag,
        boolCoreTag,
        intCoreTag,
        floatCoreTag
      ]);
      var YAML11_SCHEMA = new Schema([
        ...FAILSAFE_SCHEMA.tags,
        nullYaml11Tag,
        boolYaml11Tag,
        intYaml11Tag,
        floatYaml11Tag,
        timestampTag,
        mergeTag,
        binaryTag,
        omapTag,
        pairsTag,
        setTag
      ]);
      var DUMP_SCHEMA = YAML11_SCHEMA.withTags(_objectSpread2(_objectSpread2({}, intYaml11Tag), {}, { checkPattern: (source) => intYaml11Tag.checkPattern(source) || intCoreTag.checkPattern(source) }), _objectSpread2(_objectSpread2({}, floatYaml11Tag), {}, { checkPattern: (source) => floatYaml11Tag.checkPattern(source) || floatCoreTag.checkPattern(source) }));
      var realMapTag = defineMappingTag("tag:yaml.org,2002:map", {
        create: () => /* @__PURE__ */ new Map(),
        addPair: (container, key, value) => {
          container.set(key, value);
          return "";
        },
        has: (container, key) => container.has(key),
        keys: (container) => container.keys(),
        get: (container, key) => container.get(key),
        identify: (data) => data instanceof Map || isPlainObject(data),
        represent: (data) => {
          if (data instanceof Map) return data;
          const map = /* @__PURE__ */ new Map();
          const obj = data;
          for (const key of Object.keys(obj)) map.set(key, obj[key]);
          return map;
        }
      });
      var MAX_SEQ_KEY_ITEMS = 20;
      var MAX_SEQ_KEY_LENGTH = 256;
      function normalizeKey(key) {
        if (Array.isArray(key)) {
          let result = "";
          for (let index = 0; index < key.length; index++) {
            if (index === MAX_SEQ_KEY_ITEMS || result.length === MAX_SEQ_KEY_LENGTH) return result + "...";
            let item = key[index];
            if (Array.isArray(item)) return null;
            if (index > 0) result += ",";
            const remaining = MAX_SEQ_KEY_LENGTH - result.length;
            if (item === null || item === void 0) item = "";
            else if (typeof item === "object") {
              const cls = Object.prototype.toString.call(item);
              if (cls === "[object Object]") item = "[object Object]";
              else if (cls === "[object Uint8Array]") item = "[Binary]";
            }
            const part = String(item);
            if (part.length > remaining) return result + part.slice(0, remaining) + "...";
            result += part;
          }
          return result;
        }
        if (typeof key === "object" && key !== null) {
          const cls = Object.prototype.toString.call(key);
          if (cls === "[object Object]") return "[object Object]";
          if (cls === "[object Uint8Array]") return null;
        }
        return String(key);
      }
      var legacyMapTag = defineMappingTag("tag:yaml.org,2002:map", {
        create: () => ({}),
        identify: isPlainObject,
        represent: (o) => {
          const map = /* @__PURE__ */ new Map();
          for (const key of Object.keys(o)) map.set(key, o[key]);
          return map;
        },
        addPair: (container, key, value) => {
          const normalizedKey = normalizeKey(key);
          if (normalizedKey === null) return Array.isArray(key) ? "nested arrays are not supported inside keys" : "binary keys are not supported";
          if (normalizedKey === "__proto__") Object.defineProperty(container, normalizedKey, {
            value,
            enumerable: true,
            configurable: true,
            writable: true
          });
          else container[normalizedKey] = value;
          return "";
        },
        has: (container, key) => {
          const normalizedKey = normalizeKey(key);
          return normalizedKey !== null && Object.prototype.hasOwnProperty.call(container, normalizedKey);
        },
        keys: (container) => Object.keys(container),
        get: (container, key) => {
          const normalizedKey = String(key);
          if (!Object.prototype.hasOwnProperty.call(container, normalizedKey)) return null;
          return container[normalizedKey];
        }
      });
      var DEFAULT_SNIPPET_OPTIONS = {
        maxLength: 79,
        indent: 1,
        linesBefore: 3,
        linesAfter: 2
      };
      function getLine(buffer, lineStart, lineEnd, position, maxLineLength) {
        let head = "";
        let tail = "";
        const maxHalfLength = Math.floor(maxLineLength / 2) - 1;
        if (position - lineStart > maxHalfLength) {
          head = " ... ";
          lineStart = position - maxHalfLength + head.length;
        }
        if (lineEnd - position > maxHalfLength) {
          tail = " ...";
          lineEnd = position + maxHalfLength - tail.length;
        }
        return {
          str: head + buffer.slice(lineStart, lineEnd).replace(/\t/g, "\u2192") + tail,
          pos: position - lineStart + head.length
        };
      }
      function padStart(string, max) {
        return " ".repeat(Math.max(max - string.length, 0)) + string;
      }
      function makeSnippet(mark, options) {
        if (!mark.buffer) return null;
        const opts = _objectSpread2(_objectSpread2({}, DEFAULT_SNIPPET_OPTIONS), options);
        const re = /\r?\n|\r|\0/g;
        const lineStarts = [0];
        const lineEnds = [];
        let match;
        let foundLineNo = -1;
        while (match = re.exec(mark.buffer)) {
          lineEnds.push(match.index);
          lineStarts.push(match.index + match[0].length);
          if (mark.position <= match.index && foundLineNo < 0) foundLineNo = lineStarts.length - 2;
        }
        if (foundLineNo < 0) foundLineNo = lineStarts.length - 1;
        let result = "";
        const lineNoLength = Math.min(mark.line + opts.linesAfter, lineEnds.length).toString().length;
        const maxLineLength = opts.maxLength - (opts.indent + lineNoLength + 3);
        for (let i = 1; i <= opts.linesBefore; i++) {
          if (foundLineNo - i < 0) break;
          const line2 = getLine(mark.buffer, lineStarts[foundLineNo - i], lineEnds[foundLineNo - i], mark.position - (lineStarts[foundLineNo] - lineStarts[foundLineNo - i]), maxLineLength);
          result = `${" ".repeat(opts.indent)}${padStart((mark.line - i + 1).toString(), lineNoLength)} | ${line2.str}
${result}`;
        }
        const line = getLine(mark.buffer, lineStarts[foundLineNo], lineEnds[foundLineNo], mark.position, maxLineLength);
        result += `${" ".repeat(opts.indent)}${padStart((mark.line + 1).toString(), lineNoLength)} | ${line.str}
`;
        result += `${"-".repeat(opts.indent + lineNoLength + 3 + line.pos)}^
`;
        for (let i = 1; i <= opts.linesAfter; i++) {
          if (foundLineNo + i >= lineEnds.length) break;
          const line2 = getLine(mark.buffer, lineStarts[foundLineNo + i], lineEnds[foundLineNo + i], mark.position - (lineStarts[foundLineNo] - lineStarts[foundLineNo + i]), maxLineLength);
          result += `${" ".repeat(opts.indent)}${padStart((mark.line + i + 1).toString(), lineNoLength)} | ${line2.str}
`;
        }
        return result.replace(/\n$/, "");
      }
      function formatError(exception, compact) {
        let where = "";
        if (!exception.mark) return exception.reason;
        if (exception.mark.name) where += `in "${exception.mark.name}" `;
        where += `(${exception.mark.line + 1}:${exception.mark.column + 1})`;
        if (!compact && exception.mark.snippet) where += `

${exception.mark.snippet}`;
        return `${exception.reason} ${where}`;
      }
      var YAMLException = class YAMLException2 extends Error {
        /**
        * Optional `mark` contains source snippet data. Usually, use
        * {@link YAMLException.throwAt} instead of passing it directly.
        */
        constructor(reason, mark) {
          super();
          _defineProperty(this, "reason", void 0);
          _defineProperty(this, "mark", void 0);
          this.name = "YAMLException";
          this.reason = reason;
          this.mark = mark;
          this.message = formatError(this, false);
          if (Error.captureStackTrace) Error.captureStackTrace(this, this.constructor);
        }
        /**
        * Returns the formatted error, omitting the source snippet in compact mode.
        */
        toString(compact) {
          return `${this.name}: ${formatError(this, compact)}`;
        }
        /**
        * Builds a YAMLException with a source snippet and throws it. `source` is
        * the raw input text; `position` is an offset into it.
        */
        static throwAt(source, position, message, filename = "") {
          let line = 0;
          let lineStart = 0;
          for (let index = 0; index < position; index++) {
            const ch = source.charCodeAt(index);
            if (ch === 10) {
              line++;
              lineStart = index + 1;
            } else if (ch === 13) {
              line++;
              if (source.charCodeAt(index + 1) === 10) index++;
              lineStart = index + 1;
            }
          }
          const mark = {
            name: filename,
            buffer: source,
            position,
            line,
            column: position - lineStart
          };
          mark.snippet = makeSnippet(mark);
          throw new YAMLException2(message, mark);
        }
      };
      var EVENT_ID = {
        DOCUMENT: 1,
        SEQUENCE: 2,
        MAPPING: 3,
        SCALAR: 4,
        ALIAS: 5,
        POP: 6
      };
      var SCALAR_STYLE = {
        PLAIN: 1,
        SINGLE_QUOTED: 2,
        DOUBLE_QUOTED: 3,
        LITERAL_BLOCK: 4,
        FOLDED_BLOCK: 5
      };
      var COLLECTION_STYLE = {
        BLOCK: 1,
        FLOW: 2
      };
      var CHOMPING_MODE = {
        CLIP: 1,
        STRIP: 2,
        KEEP: 3
      };
      var NO_RANGE$3 = -1;
      function simpleEscapeSequence(c) {
        switch (c) {
          case 48:
            return "\0";
          case 97:
            return "\x07";
          case 98:
            return "\b";
          case 116:
            return "	";
          case 9:
            return "	";
          case 110:
            return "\n";
          case 118:
            return "\v";
          case 102:
            return "\f";
          case 114:
            return "\r";
          case 101:
            return "\x1B";
          case 32:
            return " ";
          case 34:
            return '"';
          case 47:
            return "/";
          case 92:
            return "\\";
          case 78:
            return "\x85";
          case 95:
            return "\xA0";
          case 76:
            return "\u2028";
          case 80:
            return "\u2029";
          default:
            return "";
        }
      }
      var simpleEscapeCheck = new Array(256);
      var simpleEscapeMap = new Array(256);
      for (let i = 0; i < 256; i++) {
        simpleEscapeCheck[i] = simpleEscapeSequence(i) ? 1 : 0;
        simpleEscapeMap[i] = simpleEscapeSequence(i);
      }
      function charFromCodepoint(c) {
        if (c <= 65535) return String.fromCharCode(c);
        return String.fromCharCode((c - 65536 >> 10) + 55296, (c - 65536 & 1023) + 56320);
      }
      function fromHexCode$1(c) {
        if (c >= 48 && c <= 57) return c - 48;
        return (c | 32) - 97 + 10;
      }
      function escapedHexLen$1(c) {
        if (c === 120) return 2;
        if (c === 117) return 4;
        return 8;
      }
      function skipFoldedBreaks(input, position, end) {
        let breaks = 0;
        while (position < end) {
          const ch = input.charCodeAt(position);
          if (ch === 10) {
            breaks++;
            position++;
          } else if (ch === 13) {
            breaks++;
            position++;
            if (input.charCodeAt(position) === 10) position++;
          } else if (ch === 32 || ch === 9) position++;
          else break;
        }
        return {
          position,
          breaks
        };
      }
      function foldedBreaks(count) {
        if (count === 1) return " ";
        return "\n".repeat(count - 1);
      }
      function getPlainValue(input, start, end) {
        let result = "";
        let position = start;
        let captureStart = start;
        let captureEnd = start;
        while (position < end) {
          const ch = input.charCodeAt(position);
          if (ch === 10 || ch === 13) {
            result += input.slice(captureStart, captureEnd);
            const fold = skipFoldedBreaks(input, position, end);
            result += foldedBreaks(fold.breaks);
            position = captureStart = captureEnd = fold.position;
          } else {
            position++;
            if (ch !== 32 && ch !== 9) captureEnd = position;
          }
        }
        return result + input.slice(captureStart, captureEnd);
      }
      function getSingleQuotedValue(input, start, end) {
        let result = "";
        let position = start;
        let captureStart = start;
        let captureEnd = start;
        while (position < end) {
          const ch = input.charCodeAt(position);
          if (ch === 39) {
            result += input.slice(captureStart, position) + "'";
            position += 2;
            captureStart = captureEnd = position;
          } else if (ch === 10 || ch === 13) {
            result += input.slice(captureStart, captureEnd);
            const fold = skipFoldedBreaks(input, position, end);
            result += foldedBreaks(fold.breaks);
            position = captureStart = captureEnd = fold.position;
          } else {
            position++;
            if (ch !== 32 && ch !== 9) captureEnd = position;
          }
        }
        return result + input.slice(captureStart, end);
      }
      function getDoubleQuotedValue(input, start, end) {
        let result = "";
        let position = start;
        let captureStart = start;
        let captureEnd = start;
        while (position < end) {
          const ch = input.charCodeAt(position);
          if (ch === 92) {
            result += input.slice(captureStart, position);
            position++;
            const escaped = input.charCodeAt(position);
            if (escaped === 10 || escaped === 13) position = skipFoldedBreaks(input, position, end).position;
            else if (escaped < 256 && simpleEscapeCheck[escaped]) {
              result += simpleEscapeMap[escaped];
              position++;
            } else {
              let hexLength = escapedHexLen$1(escaped);
              let hexResult = 0;
              for (; hexLength > 0; hexLength--) {
                position++;
                const digit = fromHexCode$1(input.charCodeAt(position));
                hexResult = (hexResult << 4) + digit;
              }
              result += charFromCodepoint(hexResult);
              position++;
            }
            captureStart = captureEnd = position;
          } else if (ch === 10 || ch === 13) {
            result += input.slice(captureStart, captureEnd);
            const fold = skipFoldedBreaks(input, position, end);
            result += foldedBreaks(fold.breaks);
            position = captureStart = captureEnd = fold.position;
          } else {
            position++;
            if (ch !== 32 && ch !== 9) captureEnd = position;
          }
        }
        return result + input.slice(captureStart, end);
      }
      function getBlockValue(input, start, end, indent, chomping, folded) {
        const textIndent = indent < 0 ? 0 : indent;
        const region = input.slice(start, end).replace(/\r\n?/g, "\n");
        const lines = region === "" ? [] : (region.endsWith("\n") ? region.slice(0, -1) : region).split("\n");
        let result = "";
        let didReadContent = false;
        let emptyLines = 0;
        let atMoreIndented = false;
        for (const line of lines) {
          let column = 0;
          while (column < textIndent && line.charCodeAt(column) === 32) column++;
          if (indent < 0 || column >= line.length) {
            emptyLines++;
            continue;
          }
          const content = line.slice(textIndent);
          const first = content.charCodeAt(0);
          if (folded) {
            if (first === 32 || first === 9) {
              atMoreIndented = true;
              result += "\n".repeat(didReadContent ? 1 + emptyLines : emptyLines);
            } else if (atMoreIndented) {
              atMoreIndented = false;
              result += "\n".repeat(emptyLines + 1);
            } else if (emptyLines === 0) {
              if (didReadContent) result += " ";
            } else result += "\n".repeat(emptyLines);
          } else result += "\n".repeat(didReadContent ? 1 + emptyLines : emptyLines);
          result += content;
          didReadContent = true;
          emptyLines = 0;
        }
        if (chomping === CHOMPING_MODE.KEEP) result += "\n".repeat(didReadContent ? 1 + emptyLines : emptyLines);
        else if (chomping !== CHOMPING_MODE.STRIP) {
          if (didReadContent) result += "\n";
        }
        return result;
      }
      function getScalarValue(input, scalar) {
        if (scalar.valueStart === NO_RANGE$3) return "";
        const { valueStart, valueEnd } = scalar;
        if (scalar.fast) return input.slice(valueStart, valueEnd);
        switch (scalar.style) {
          case SCALAR_STYLE.SINGLE_QUOTED:
            return getSingleQuotedValue(input, valueStart, valueEnd);
          case SCALAR_STYLE.DOUBLE_QUOTED:
            return getDoubleQuotedValue(input, valueStart, valueEnd);
          case SCALAR_STYLE.LITERAL_BLOCK:
            return getBlockValue(input, valueStart, valueEnd, scalar.indent, scalar.chomping, false);
          case SCALAR_STYLE.FOLDED_BLOCK:
            return getBlockValue(input, valueStart, valueEnd, scalar.indent, scalar.chomping, true);
          default:
            return getPlainValue(input, valueStart, valueEnd);
        }
      }
      var DEFAULT_TAG_HANDLERS = Object.assign(/* @__PURE__ */ Object.create(null), {
        "!": "!",
        "!!": "tag:yaml.org,2002:"
      });
      var TAG_SUFFIX_CHARS = "-#;/?:@&=+$_.~*'()";
      var TAG_URI_CHARS = TAG_SUFFIX_CHARS + "!,[]";
      var HEX = "0123456789ABCDEF";
      function percentByte(byte) {
        return "%" + HEX[byte >> 4] + HEX[byte & 15];
      }
      function tagPercentEncode(source, isSuffix) {
        const allowed = isSuffix ? TAG_SUFFIX_CHARS : TAG_URI_CHARS;
        let result = "";
        for (let index = 0; index < source.length; index++) {
          let ch = source.charCodeAt(index);
          if (ch >= 48 && ch <= 57 || ch >= 65 && ch <= 90 || ch >= 97 && ch <= 122 || allowed.includes(source[index])) {
            result += source[index];
            continue;
          }
          if (ch >= 55296 && ch <= 56319) ch = 65536 + ((ch & 1023) << 10) + (source.charCodeAt(++index) & 1023);
          if (ch < 128) result += percentByte(ch);
          else if (ch < 2048) result += percentByte(192 | ch >> 6) + percentByte(128 | ch & 63);
          else if (ch < 65536) result += percentByte(224 | ch >> 12) + percentByte(128 | ch >> 6 & 63) + percentByte(128 | ch & 63);
          else result += percentByte(240 | ch >> 18) + percentByte(128 | ch >> 12 & 63) + percentByte(128 | ch >> 6 & 63) + percentByte(128 | ch & 63);
        }
        return result;
      }
      function tagPercentDecode(source) {
        let result = "";
        let index = 0;
        while (index < source.length) {
          if (source.charCodeAt(index) !== 37) {
            result += source[index++];
            continue;
          }
          let ch = parseInt(source.slice(index + 1, index + 3), 16);
          index += 3;
          if (ch >= 192) {
            let remaining = ch < 224 ? 1 : ch < 240 ? 2 : 3;
            ch &= (1 << 6 - remaining) - 1;
            while (remaining-- > 0) {
              ch = ch << 6 | parseInt(source.slice(index + 1, index + 3), 16) & 63;
              index += 3;
            }
          }
          if (ch < 65536) result += String.fromCharCode(ch);
          else {
            ch -= 65536;
            result += String.fromCharCode(55296 | ch >> 10, 56320 | ch & 1023);
          }
        }
        return result;
      }
      function tagNameFull(rawTag2, tagHandlers) {
        var _ref, _tagHandlers$handle;
        if (rawTag2.startsWith("!<") && rawTag2.endsWith(">")) return tagPercentDecode(rawTag2.slice(2, -1));
        const handleEnd = rawTag2.indexOf("!", 1);
        const handle = handleEnd === -1 ? "!" : rawTag2.slice(0, handleEnd + 1);
        return tagPercentDecode((_ref = (_tagHandlers$handle = tagHandlers === null || tagHandlers === void 0 ? void 0 : tagHandlers[handle]) !== null && _tagHandlers$handle !== void 0 ? _tagHandlers$handle : DEFAULT_TAG_HANDLERS[handle]) !== null && _ref !== void 0 ? _ref : handle) + tagPercentDecode(rawTag2.slice(handle.length));
      }
      function tagNameShort(fullTag) {
        let tag = fullTag;
        if (tag.charCodeAt(0) === 33) {
          tag = tag.slice(1);
          return `!${tagPercentEncode(tag, true)}`;
        }
        if (tag.slice(0, 18) === "tag:yaml.org,2002:") return `!!${tagPercentEncode(tag.slice(18), true)}`;
        return `!<${tagPercentEncode(tag, false)}>`;
      }
      var NO_RANGE$2 = -1;
      var MERGE_TAG_NAME = "tag:yaml.org,2002:merge";
      var DEFAULT_CONSTRUCTOR_OPTIONS = {
        filename: "",
        schema: CORE_SCHEMA,
        json: false,
        maxTotalMergeKeys: 1e4,
        maxAliases: -1
      };
      function eventPosition$1(event) {
        if ("tagStart" in event && event.tagStart !== NO_RANGE$2) return event.tagStart;
        if ("anchorStart" in event && event.anchorStart !== NO_RANGE$2) return event.anchorStart;
        if ("valueStart" in event && event.valueStart !== NO_RANGE$2) return event.valueStart;
        if ("start" in event) return event.start;
        return 0;
      }
      function throwError$1(state, message) {
        YAMLException.throwAt(state.source, state.position, message, state.filename);
      }
      function finalizeCollection(state, position, tag, carrier) {
        try {
          return tag.finalize(carrier);
        } catch (error) {
          if (error instanceof YAMLException) throw error;
          YAMLException.throwAt(state.source, position, error instanceof Error ? error.message : String(error), state.filename);
        }
      }
      function constructScalar(state, event) {
        const source = getScalarValue(state.source, event);
        const rawTag2 = event.tagStart === NO_RANGE$2 ? "" : state.source.slice(event.tagStart, event.tagEnd);
        const strTag2 = state.schema.defaultScalarTag;
        if (rawTag2 !== "") {
          var _state$schema$lookupM;
          if (rawTag2 === "!") return {
            value: source,
            tag: strTag2
          };
          const tagName = tagNameFull(rawTag2, state.tagHandlers);
          const scalarTag = state.schema.lookupScalarTag(tagName);
          if (scalarTag) {
            const result = scalarTag.resolve(source, true, tagName);
            if (result === NOT_RESOLVED) throwError$1(state, `cannot resolve a node with !<${tagName}> explicit tag`);
            return {
              value: result,
              tag: scalarTag
            };
          }
          const collectionTagDef = (_state$schema$lookupM = state.schema.lookupMappingTag(tagName)) !== null && _state$schema$lookupM !== void 0 ? _state$schema$lookupM : state.schema.lookupSequenceTag(tagName);
          if (collectionTagDef) {
            if (source !== "") throwError$1(state, `cannot resolve a node with !<${tagName}> explicit tag`);
            const carrier = collectionTagDef.create(tagName);
            return {
              value: collectionTagDef.carrierIsResult ? carrier : finalizeCollection(state, state.position, collectionTagDef, carrier),
              tag: collectionTagDef
            };
          }
          throwError$1(state, `unknown scalar tag !<${tagName}>`);
        }
        if (event.style === SCALAR_STYLE.PLAIN) return state.schema.resolveImplicitScalarTag(source);
        return {
          value: strTag2.resolve(source, false, strTag2.tagName),
          tag: strTag2
        };
      }
      function collectionTagName(state, event, defaultTagName) {
        const rawTag2 = event.tagStart === NO_RANGE$2 ? "" : state.source.slice(event.tagStart, event.tagEnd);
        return rawTag2 === "" || rawTag2 === "!" ? defaultTagName : tagNameFull(rawTag2, state.tagHandlers);
      }
      function isMappingTag(tag) {
        return tag.nodeKind === "mapping";
      }
      function chargeMergeWork(state) {
        state.totalMergeKeys++;
        if (state.maxTotalMergeKeys !== -1 && state.totalMergeKeys > state.maxTotalMergeKeys) throwError$1(state, `merge keys exceeded maxTotalMergeKeys (${state.maxTotalMergeKeys})`);
      }
      function mergeKeys(state, frame, source, sourceTag) {
        chargeMergeWork(state);
        for (const sourceKey of sourceTag.keys(source)) {
          var _frame$overridable;
          chargeMergeWork(state);
          if (frame.tag.has(frame.value, sourceKey)) continue;
          const err = frame.tag.addPair(frame.value, sourceKey, sourceTag.get(source, sourceKey));
          if (err) throwError$1(state, err);
          (_frame$overridable = frame.overridable) !== null && _frame$overridable !== void 0 || (frame.overridable = /* @__PURE__ */ new Set());
          frame.overridable.add(sourceKey);
        }
      }
      function mergeSource(state, frame, source, sourceTag) {
        state.position = frame.keyPosition;
        if (isMappingTag(sourceTag)) mergeKeys(state, frame, source, sourceTag);
        else if (sourceTag.nodeKind === "sequence" && Array.isArray(source)) {
          if (source.length > 100) throwError$1(state, "abnormal merge sequence size");
          for (const element of source) {
            const elementTag = state.nodeTags.get(element);
            if (!elementTag) throwError$1(state, "cannot merge mappings; the provided source object is unacceptable");
            mergeKeys(state, frame, element, elementTag);
          }
        } else throwError$1(state, "cannot merge mappings; the provided source object is unacceptable");
      }
      function addMappingValue(state, frame, key, value, tag) {
        var _frame$overridable2, _frame$overridable3;
        state.position = frame.keyPosition;
        if (frame.keyIsMerge) {
          mergeSource(state, frame, value, tag);
          return;
        }
        if (!state.json && frame.tag.has(frame.value, key) && !((_frame$overridable2 = frame.overridable) === null || _frame$overridable2 === void 0 ? void 0 : _frame$overridable2.has(key))) throwError$1(state, "duplicated mapping key");
        const err = frame.tag.addPair(frame.value, key, value);
        if (err) throwError$1(state, err);
        (_frame$overridable3 = frame.overridable) === null || _frame$overridable3 === void 0 || _frame$overridable3.delete(key);
      }
      function addValue(state, value, tag) {
        const frame = state.frames[state.frames.length - 1];
        if (frame.kind === "document") {
          frame.value = value;
          frame.hasValue = true;
        } else if (frame.kind === "sequence") {
          if (isMappingTag(tag)) state.nodeTags.set(value, tag);
          const err = frame.tag.addItem(frame.value, value, frame.index++);
          if (err) throwError$1(state, err);
        } else if (frame.hasKey) {
          const key = frame.key;
          frame.key = void 0;
          frame.hasKey = false;
          addMappingValue(state, frame, key, value, tag);
        } else {
          frame.key = value;
          frame.keyPosition = state.position;
          frame.hasKey = true;
          frame.keyIsMerge = tag.tagName === MERGE_TAG_NAME;
        }
      }
      function storeAnchor(state, event, value, tag, isValueFinal) {
        if (event.anchorStart !== NO_RANGE$2) {
          const anchor = {
            value,
            tag,
            isValueFinal
          };
          state.anchors.set(state.source.slice(event.anchorStart, event.anchorEnd), anchor);
          return anchor;
        }
        return null;
      }
      function constructFromEvents(events, options) {
        const state = _objectSpread2(_objectSpread2(_objectSpread2({}, DEFAULT_CONSTRUCTOR_OPTIONS), options), {}, {
          events,
          documents: [],
          eventIndex: 0,
          position: 0,
          frames: [],
          anchors: /* @__PURE__ */ new Map(),
          nodeTags: /* @__PURE__ */ new Map(),
          tagHandlers: /* @__PURE__ */ Object.create(null),
          totalMergeKeys: 0,
          aliasCount: 0
        });
        while (state.eventIndex < state.events.length) {
          const event = state.events[state.eventIndex++];
          state.position = eventPosition$1(event);
          switch (event.type) {
            case EVENT_ID.DOCUMENT:
              state.anchors = /* @__PURE__ */ new Map();
              state.nodeTags = /* @__PURE__ */ new Map();
              state.aliasCount = 0;
              state.tagHandlers = /* @__PURE__ */ Object.create(null);
              for (const directive of event.directives) if (directive.kind === "tag") state.tagHandlers[directive.handle] = directive.prefix;
              state.frames.push({
                kind: "document",
                position: state.position,
                value: void 0,
                hasValue: false
              });
              break;
            case EVENT_ID.SCALAR: {
              const { value, tag } = constructScalar(state, event);
              storeAnchor(state, event, value, tag, true);
              addValue(state, value, tag);
              break;
            }
            case EVENT_ID.SEQUENCE: {
              const tagName = collectionTagName(state, event, "tag:yaml.org,2002:seq");
              const tag = state.schema.lookupSequenceTag(tagName);
              if (!tag) throwError$1(state, `unknown sequence tag !<${tagName}>`);
              const value = tag.create(tagName);
              const anchor = storeAnchor(state, event, value, tag, tag.carrierIsResult);
              state.frames.push({
                kind: "sequence",
                position: state.position,
                value,
                tag,
                anchor,
                index: 0
              });
              break;
            }
            case EVENT_ID.MAPPING: {
              const tagName = collectionTagName(state, event, "tag:yaml.org,2002:map");
              const tag = state.schema.lookupMappingTag(tagName);
              if (!tag) throwError$1(state, `unknown mapping tag !<${tagName}>`);
              const value = tag.create(tagName);
              const anchor = storeAnchor(state, event, value, tag, tag.carrierIsResult);
              state.frames.push({
                kind: "mapping",
                position: state.position,
                value,
                tag,
                anchor,
                key: void 0,
                keyPosition: state.position,
                hasKey: false,
                keyIsMerge: false,
                overridable: null
              });
              break;
            }
            case EVENT_ID.ALIAS: {
              if (state.maxAliases !== -1 && ++state.aliasCount > state.maxAliases) throwError$1(state, `aliases exceeded maxAliases (${state.maxAliases})`);
              const name = state.source.slice(event.anchorStart, event.anchorEnd);
              const anchor = state.anchors.get(name);
              if (!anchor) throwError$1(state, `unidentified alias "${name}"`);
              if (!anchor.isValueFinal) throwError$1(state, `recursive alias "${name}" is not supported for tag ${anchor.tag.tagName} because it uses finalize()`);
              addValue(state, anchor.value, anchor.tag);
              break;
            }
            case EVENT_ID.POP: {
              const frame = state.frames.pop();
              if (frame.kind === "mapping" && frame.hasKey) {
                state.position = frame.keyPosition;
                throwError$1(state, "incomplete mapping pair in event stream");
              }
              if (frame.kind === "document") state.documents.push(frame.value);
              else {
                const value = frame.tag.carrierIsResult ? frame.value : finalizeCollection(state, frame.position, frame.tag, frame.value);
                if (frame.anchor) {
                  frame.anchor.value = value;
                  frame.anchor.isValueFinal = true;
                }
                addValue(state, value, frame.tag);
              }
              break;
            }
          }
        }
        return state.documents;
      }
      var NO_RANGE$1 = -1;
      var HAS_OWN = Object.prototype.hasOwnProperty;
      var CONTEXT_FLOW_IN = 1;
      var CONTEXT_FLOW_OUT = 2;
      var CONTEXT_BLOCK_IN = 3;
      var CONTEXT_BLOCK_OUT = 4;
      var PATTERN_NON_PRINTABLE = /[\x00-\x08\x0B\x0C\x0E-\x1F\x7F-\x84\x86-\x9F\uFFFE\uFFFF]|[\uD800-\uDBFF](?![\uDC00-\uDFFF])|(?:[^\uD800-\uDBFF]|^)[\uDC00-\uDFFF]/;
      var PATTERN_FLOW_INDICATORS = /[,\[\]{}]/;
      var PATTERN_TAG_HANDLE = /^(?:!|!!|![0-9A-Za-z-]+!)$/;
      var NS_URI_CHAR = String.raw`(?:%[0-9A-Fa-f]{2}|[0-9A-Za-z\-#;/?:@&=+$,_.!~*'()\[\]])`;
      var NS_TAG_CHAR = String.raw`(?:%[0-9A-Fa-f]{2}|[0-9A-Za-z\-#;/?:@&=+$.~*'()_])`;
      var PATTERN_TAG_URI = new RegExp(`^(?:${NS_URI_CHAR})*$`);
      var PATTERN_TAG_SUFFIX = new RegExp(`^(?:${NS_TAG_CHAR})+$`);
      var PATTERN_TAG_PREFIX = new RegExp(`^(?:!(?:${NS_URI_CHAR})*|${NS_TAG_CHAR}(?:${NS_URI_CHAR})*)$`);
      var DEFAULT_PARSER_OPTIONS = {
        filename: "",
        maxDepth: 100
      };
      function addDocumentEvent(state, explicitStart, explicitEnd) {
        state.events.push({
          type: EVENT_ID.DOCUMENT,
          explicitStart,
          explicitEnd,
          directives: state.directives
        });
      }
      function addSequenceEvent(state, start, anchorStart, anchorEnd, tagStart, tagEnd, style) {
        state.events.push({
          type: EVENT_ID.SEQUENCE,
          start,
          anchorStart,
          anchorEnd,
          tagStart,
          tagEnd,
          style
        });
      }
      function addMappingEvent(state, start, anchorStart, anchorEnd, tagStart, tagEnd, style) {
        state.events.push({
          type: EVENT_ID.MAPPING,
          start,
          anchorStart,
          anchorEnd,
          tagStart,
          tagEnd,
          style
        });
      }
      function insertFlowPairMappingEvent(state, snapshot) {
        state.events.splice(snapshot.eventsLength, 0, {
          type: EVENT_ID.MAPPING,
          start: snapshot.position,
          anchorStart: NO_RANGE$1,
          anchorEnd: NO_RANGE$1,
          tagStart: NO_RANGE$1,
          tagEnd: NO_RANGE$1,
          style: COLLECTION_STYLE.FLOW
        });
      }
      function addScalarEvent(state, valueStart, valueEnd, anchorStart, anchorEnd, tagStart, tagEnd, style, chomping = CHOMPING_MODE.CLIP, indent = -1, fast = false) {
        state.events.push({
          type: EVENT_ID.SCALAR,
          valueStart,
          valueEnd,
          anchorStart,
          anchorEnd,
          tagStart,
          tagEnd,
          style,
          chomping,
          indent,
          fast
        });
      }
      function addAliasEvent(state, anchorStart, anchorEnd) {
        state.events.push({
          type: EVENT_ID.ALIAS,
          anchorStart,
          anchorEnd
        });
      }
      function addPopEvent(state) {
        state.events.push({ type: EVENT_ID.POP });
      }
      function addEmptyScalarEvent(state) {
        addScalarEvent(state, NO_RANGE$1, NO_RANGE$1, NO_RANGE$1, NO_RANGE$1, NO_RANGE$1, NO_RANGE$1, SCALAR_STYLE.PLAIN);
      }
      function emptyProperties() {
        return {
          anchorStart: NO_RANGE$1,
          anchorEnd: NO_RANGE$1,
          tagStart: NO_RANGE$1,
          tagEnd: NO_RANGE$1
        };
      }
      function snapshotState(state) {
        return {
          position: state.position,
          line: state.line,
          lineStart: state.lineStart,
          lineIndent: state.lineIndent,
          firstTabInLine: state.firstTabInLine,
          eventsLength: state.events.length
        };
      }
      function restoreState(state, snapshot) {
        state.position = snapshot.position;
        state.line = snapshot.line;
        state.lineStart = snapshot.lineStart;
        state.lineIndent = snapshot.lineIndent;
        state.firstTabInLine = snapshot.firstTabInLine;
        state.events.length = snapshot.eventsLength;
      }
      function throwError(state, message) {
        YAMLException.throwAt(state.input.slice(0, state.length), state.position, message, state.filename);
      }
      function isEol(c) {
        return c === 10 || c === 13;
      }
      function isWhiteSpace(c) {
        return c === 9 || c === 32;
      }
      function isWsOrEol(c) {
        return isWhiteSpace(c) || isEol(c);
      }
      function isWsOrEolOrEnd(c) {
        return c === 0 || isWsOrEol(c);
      }
      function isFlowIndicator(c) {
        return c === 44 || c === 91 || c === 93 || c === 123 || c === 125;
      }
      function fromDecimalCode(c) {
        return c >= 48 && c <= 57 ? c - 48 : -1;
      }
      function fromHexCode(c) {
        if (c >= 48 && c <= 57) return c - 48;
        const lc = c | 32;
        if (lc >= 97 && lc <= 102) return lc - 97 + 10;
        return -1;
      }
      function escapedHexLen(c) {
        if (c === 120) return 2;
        if (c === 117) return 4;
        if (c === 85) return 8;
        return 0;
      }
      function isSimpleEscape(c) {
        return c === 48 || c === 97 || c === 98 || c === 116 || c === 9 || c === 110 || c === 118 || c === 102 || c === 114 || c === 101 || c === 32 || c === 34 || c === 47 || c === 92 || c === 78 || c === 95 || c === 76 || c === 80;
      }
      function consumeLineBreak(state) {
        if (state.input.charCodeAt(state.position) === 10) state.position++;
        else {
          state.position++;
          if (state.input.charCodeAt(state.position) === 10) state.position++;
        }
        state.line++;
        state.lineStart = state.position;
        state.lineIndent = 0;
        state.firstTabInLine = -1;
      }
      function skipSeparationSpace(state, allowComments) {
        let lineBreaks = 0;
        let ch = state.input.charCodeAt(state.position);
        let hasSeparation = state.position === state.lineStart || isWsOrEol(state.input.charCodeAt(state.position - 1));
        while (ch !== 0) {
          while (isWhiteSpace(ch)) {
            hasSeparation = true;
            if (ch === 9 && state.firstTabInLine === -1) state.firstTabInLine = state.position;
            ch = state.input.charCodeAt(++state.position);
          }
          if (allowComments && hasSeparation && ch === 35) do
            ch = state.input.charCodeAt(++state.position);
          while (!isEol(ch) && ch !== 0);
          if (!isEol(ch)) break;
          consumeLineBreak(state);
          lineBreaks++;
          hasSeparation = true;
          ch = state.input.charCodeAt(state.position);
          while (ch === 32) {
            state.lineIndent++;
            ch = state.input.charCodeAt(++state.position);
          }
        }
        return lineBreaks;
      }
      function testDocumentSeparator(state, position = state.position) {
        const ch = state.input.charCodeAt(position);
        if ((ch === 45 || ch === 46) && ch === state.input.charCodeAt(position + 1) && ch === state.input.charCodeAt(position + 2)) {
          const following = state.input.charCodeAt(position + 3);
          return following === 0 || isWsOrEol(following);
        }
        return false;
      }
      function skipByteOrderMark(state) {
        if (state.position === state.lineStart && state.input.charCodeAt(state.position) === 65279) {
          state.position++;
          state.lineStart = state.position;
        }
      }
      function testDocumentBoundary(state) {
        if (state.position !== state.lineStart) return false;
        if (testDocumentSeparator(state)) return true;
        if (state.input.charCodeAt(state.position) !== 65279) return false;
        const snapshot = snapshotState(state);
        skipByteOrderMark(state);
        skipSeparationSpace(state, true);
        const ch = state.input.charCodeAt(state.position);
        const result = state.position === state.lineStart && (ch === 37 || ch === 45 && testDocumentSeparator(state));
        restoreState(state, snapshot);
        return result;
      }
      function skipUntilLineEnd(state) {
        let ch = state.input.charCodeAt(state.position);
        while (ch !== 0 && !isEol(ch)) ch = state.input.charCodeAt(++state.position);
      }
      function checkPrintable(state, start, end) {
        const match = PATTERN_NON_PRINTABLE.exec(state.input.slice(start, end));
        if (match !== null) {
          state.position = start + match.index + match[0].length - 1;
          throwError(state, "the stream contains non-printable characters");
        }
      }
      function readTagProperty(state, props, inFlow) {
        if (state.input.charCodeAt(state.position) !== 33) return false;
        if (props.tagStart !== NO_RANGE$1) throwError(state, "duplication of a tag property");
        const start = state.position;
        let isVerbatim = false;
        let isNamed = false;
        let tagHandle = "!";
        let ch = state.input.charCodeAt(++state.position);
        if (ch === 60) {
          isVerbatim = true;
          ch = state.input.charCodeAt(++state.position);
        } else if (ch === 33) {
          isNamed = true;
          tagHandle = "!!";
          ch = state.input.charCodeAt(++state.position);
        }
        let suffixStart = state.position;
        let tagName;
        if (isVerbatim) {
          while (ch !== 0 && ch !== 62) ch = state.input.charCodeAt(++state.position);
          if (ch !== 62) throwError(state, "unexpected end of the stream within a verbatim tag");
          tagName = state.input.slice(suffixStart, state.position);
          state.position++;
        } else {
          while (ch !== 0 && !isWsOrEol(ch) && !(inFlow && isFlowIndicator(ch))) {
            if (ch === 33) {
              if (!isNamed) {
                tagHandle = state.input.slice(suffixStart - 1, state.position + 1);
                if (!PATTERN_TAG_HANDLE.test(tagHandle)) throwError(state, "named tag handle cannot contain such characters");
                isNamed = true;
                suffixStart = state.position + 1;
              } else throwError(state, "tag suffix cannot contain exclamation marks");
            }
            ch = state.input.charCodeAt(++state.position);
          }
          tagName = state.input.slice(suffixStart, state.position);
          if (PATTERN_FLOW_INDICATORS.test(tagName)) throwError(state, "tag suffix cannot contain flow indicator characters");
        }
        if (tagName && !(isVerbatim ? PATTERN_TAG_URI.test(tagName) : PATTERN_TAG_SUFFIX.test(tagName))) throwError(state, `tag name cannot contain such characters: ${tagName}`);
        if (!isVerbatim && tagHandle !== "!" && tagHandle !== "!!" && !HAS_OWN.call(state.tagHandlers, tagHandle)) throwError(state, `undeclared tag handle "${tagHandle}"`);
        props.tagStart = start;
        props.tagEnd = state.position;
        return true;
      }
      function readAnchorProperty(state, props) {
        if (state.input.charCodeAt(state.position) !== 38) return false;
        if (props.anchorStart !== NO_RANGE$1) throwError(state, "duplication of an anchor property");
        state.position++;
        const start = state.position;
        while (state.input.charCodeAt(state.position) !== 0 && !isWsOrEol(state.input.charCodeAt(state.position)) && !isFlowIndicator(state.input.charCodeAt(state.position))) state.position++;
        if (state.position === start) throwError(state, "name of an anchor node must contain at least one character");
        props.anchorStart = start;
        props.anchorEnd = state.position;
        return true;
      }
      function readAlias(state, props) {
        if (state.input.charCodeAt(state.position) !== 42) return false;
        if (props.anchorStart !== NO_RANGE$1 || props.tagStart !== NO_RANGE$1) throwError(state, "alias node should not have any properties");
        state.position++;
        const start = state.position;
        while (state.input.charCodeAt(state.position) !== 0 && !isWsOrEol(state.input.charCodeAt(state.position)) && !isFlowIndicator(state.input.charCodeAt(state.position))) state.position++;
        if (state.position === start) throwError(state, "name of an alias node must contain at least one character");
        addAliasEvent(state, start, state.position);
        return true;
      }
      function readFlowScalarBreak(state, nodeIndent) {
        skipSeparationSpace(state, false);
        if (state.lineIndent < nodeIndent) throwError(state, "deficient indentation");
      }
      function readSingleQuotedScalar(state, nodeIndent, props) {
        if (state.input.charCodeAt(state.position) !== 39) return false;
        state.position++;
        const start = state.position;
        let simple = true;
        while (state.input.charCodeAt(state.position) !== 0) {
          const ch = state.input.charCodeAt(state.position);
          if (ch === 39) {
            if (state.input.charCodeAt(state.position + 1) === 39) {
              simple = false;
              state.position += 2;
              continue;
            }
            const end = state.position;
            state.position++;
            addScalarEvent(state, start, end, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, SCALAR_STYLE.SINGLE_QUOTED, CHOMPING_MODE.CLIP, -1, simple);
            return true;
          }
          if (isEol(ch)) {
            simple = false;
            readFlowScalarBreak(state, nodeIndent);
          } else if (state.position === state.lineStart && testDocumentSeparator(state)) throwError(state, "unexpected end of the document within a single quoted scalar");
          else if (ch !== 9 && ch < 32) throwError(state, "expected valid JSON character");
          else state.position++;
        }
        throwError(state, "unexpected end of the stream within a single quoted scalar");
      }
      function readDoubleQuotedScalar(state, nodeIndent, props) {
        if (state.input.charCodeAt(state.position) !== 34) return false;
        state.position++;
        const start = state.position;
        let simple = true;
        while (state.input.charCodeAt(state.position) !== 0) {
          const ch = state.input.charCodeAt(state.position);
          if (ch === 34) {
            const end = state.position;
            state.position++;
            addScalarEvent(state, start, end, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, SCALAR_STYLE.DOUBLE_QUOTED, CHOMPING_MODE.CLIP, -1, simple);
            return true;
          }
          if (ch === 92) {
            simple = false;
            const escapeStart = state.position;
            const escaped = state.input.charCodeAt(++state.position);
            if (isEol(escaped)) readFlowScalarBreak(state, nodeIndent);
            else if (isSimpleEscape(escaped)) state.position++;
            else {
              let hexLength = escapedHexLen(escaped);
              let codePoint = 0;
              if (hexLength === 0) throwError(state, "unknown escape sequence");
              while (hexLength-- > 0) {
                state.position++;
                const digit = fromHexCode(state.input.charCodeAt(state.position));
                if (digit < 0) throwError(state, "expected hexadecimal character");
                codePoint = codePoint * 16 + digit;
              }
              if (codePoint > 1114111) {
                state.position = escapeStart;
                throwError(state, "expected a valid Unicode code point");
              }
              state.position++;
            }
          } else if (isEol(ch)) {
            simple = false;
            readFlowScalarBreak(state, nodeIndent);
          } else if (state.position === state.lineStart && testDocumentSeparator(state)) throwError(state, "unexpected end of the document within a double quoted scalar");
          else if (ch !== 9 && ch < 32) throwError(state, "expected valid JSON character");
          else state.position++;
        }
        throwError(state, "unexpected end of the stream within a double quoted scalar");
      }
      function readBlockScalar(state, parentIndent, props) {
        const ch = state.input.charCodeAt(state.position);
        let chomping = CHOMPING_MODE.CLIP;
        let indent = -1;
        let detectedIndent = false;
        if (ch !== 124 && ch !== 62) return false;
        const style = ch === 124 ? SCALAR_STYLE.LITERAL_BLOCK : SCALAR_STYLE.FOLDED_BLOCK;
        state.position++;
        while (state.input.charCodeAt(state.position) !== 0) {
          const current = state.input.charCodeAt(state.position);
          const digit = fromDecimalCode(current);
          if (current === 43 || current === 45) {
            if (chomping !== CHOMPING_MODE.CLIP) throwError(state, "repeat of a chomping mode identifier");
            chomping = current === 43 ? CHOMPING_MODE.KEEP : CHOMPING_MODE.STRIP;
            state.position++;
          } else if (digit >= 0) {
            if (digit === 0) throwError(state, "bad explicit indentation width of a block scalar; it cannot be less than one");
            if (detectedIndent) throwError(state, "repeat of an indentation width identifier");
            indent = parentIndent + digit - 1;
            detectedIndent = true;
            state.position++;
          } else break;
        }
        let hadWhitespace = false;
        while (isWhiteSpace(state.input.charCodeAt(state.position))) {
          hadWhitespace = true;
          state.position++;
        }
        if (hadWhitespace && state.input.charCodeAt(state.position) === 35) skipUntilLineEnd(state);
        if (isEol(state.input.charCodeAt(state.position))) consumeLineBreak(state);
        else if (state.input.charCodeAt(state.position) !== 0) throwError(state, "a line break is expected");
        let contentIndent = detectedIndent ? indent : -1;
        let maxLeadingIndent = 0;
        const valueStart = state.position;
        let valueEnd = state.position;
        while (state.input.charCodeAt(state.position) !== 0) {
          const linePosition = state.position;
          let column = 0;
          while (state.input.charCodeAt(linePosition + column) === 32) column++;
          const first = state.input.charCodeAt(linePosition + column);
          if (first === 0) {
            if (contentIndent >= 0) {
              if (column > contentIndent) valueEnd = linePosition + column;
            } else if (column > 0) valueEnd = linePosition + column;
            break;
          }
          if (testDocumentBoundary(state)) break;
          if (!detectedIndent && contentIndent === -1 && isEol(first)) maxLeadingIndent = Math.max(maxLeadingIndent, column);
          if (!detectedIndent && contentIndent === -1 && !isEol(first)) {
            if (first === 9 && column < parentIndent) {
              state.position = linePosition + column;
              throwError(state, "tab characters must not be used in indentation");
            }
            if (column >= parentIndent && column < maxLeadingIndent) {
              state.position = linePosition + column;
              throwError(state, "bad indentation of a mapping entry");
            }
          }
          if (contentIndent === -1 && first !== 0 && !isEol(first) && column < parentIndent) {
            state.lineIndent = column;
            state.position = linePosition + column;
            break;
          }
          if (!detectedIndent && first !== 0 && !isEol(first) && contentIndent === -1) contentIndent = column;
          const requiredIndent = contentIndent === -1 ? parentIndent + 1 : contentIndent;
          if (first !== 0 && !isEol(first) && column < requiredIndent) {
            state.lineIndent = column;
            state.position = linePosition + column;
            break;
          }
          skipUntilLineEnd(state);
          valueEnd = state.position;
          if (isEol(state.input.charCodeAt(state.position))) {
            consumeLineBreak(state);
            valueEnd = state.position;
          }
        }
        checkPrintable(state, valueStart, valueEnd);
        addScalarEvent(state, valueStart, valueEnd, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, style, chomping, contentIndent);
        return true;
      }
      function canStartPlainScalar(state, nodeContext) {
        const ch = state.input.charCodeAt(state.position);
        const inFlow = nodeContext === CONTEXT_FLOW_IN;
        if (ch === 0 || isWsOrEol(ch) || ch === 35 || ch === 38 || ch === 42 || ch === 33 || ch === 124 || ch === 62 || ch === 39 || ch === 34 || ch === 37 || ch === 64 || ch === 96 || isFlowIndicator(ch)) return false;
        if (ch === 63 || ch === 45) {
          const following = state.input.charCodeAt(state.position + 1);
          if (isWsOrEolOrEnd(following) || inFlow && isFlowIndicator(following)) return false;
        }
        return true;
      }
      function readPlainScalar(state, nodeIndent, nodeContext, props) {
        if (!canStartPlainScalar(state, nodeContext)) return false;
        const start = state.position;
        let end = state.position;
        let ch = state.input.charCodeAt(state.position);
        const inFlow = nodeContext === CONTEXT_FLOW_IN;
        let multiline = false;
        while (ch !== 0) {
          if (testDocumentBoundary(state)) break;
          if (ch === 58) {
            const following = state.input.charCodeAt(state.position + 1);
            if (isWsOrEolOrEnd(following) || inFlow && isFlowIndicator(following)) break;
          } else if (ch === 35) {
            if (isWsOrEol(state.input.charCodeAt(state.position - 1))) break;
          } else if (inFlow && isFlowIndicator(ch)) break;
          else if (isEol(ch)) {
            const savedPosition = state.position;
            const savedLine = state.line;
            const savedLineStart = state.lineStart;
            const savedLineIndent = state.lineIndent;
            skipSeparationSpace(state, false);
            if (state.lineIndent >= nodeIndent) {
              multiline = true;
              ch = state.input.charCodeAt(state.position);
              continue;
            }
            state.position = savedPosition;
            state.line = savedLine;
            state.lineStart = savedLineStart;
            state.lineIndent = savedLineIndent;
            break;
          }
          if (!isWhiteSpace(ch)) end = state.position + 1;
          ch = state.input.charCodeAt(++state.position);
        }
        if (end === start) return false;
        checkPrintable(state, start, end);
        addScalarEvent(state, start, end, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, SCALAR_STYLE.PLAIN, CHOMPING_MODE.CLIP, -1, !multiline);
        return true;
      }
      function skipFlowSeparationSpace(state, nodeIndent) {
        const startLine = state.line;
        skipSeparationSpace(state, true);
        if (state.line > startLine && state.lineIndent < nodeIndent || state.firstTabInLine !== -1 && state.lineIndent < nodeIndent) throwError(state, "deficient indentation");
      }
      function readFlowCollection(state, nodeIndent, props) {
        const ch = state.input.charCodeAt(state.position);
        const isMapping = ch === 123;
        const start = state.position;
        let readNext = true;
        if (ch !== 91 && ch !== 123) return false;
        const terminator = isMapping ? 125 : 93;
        if (isMapping) addMappingEvent(state, start, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, COLLECTION_STYLE.FLOW);
        else addSequenceEvent(state, start, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, COLLECTION_STYLE.FLOW);
        state.position++;
        while (state.input.charCodeAt(state.position) !== 0) {
          skipFlowSeparationSpace(state, nodeIndent);
          let ch2 = state.input.charCodeAt(state.position);
          if (ch2 === terminator) {
            state.position++;
            addPopEvent(state);
            return true;
          } else if (!readNext) throwError(state, "missed comma between flow collection entries");
          else if (ch2 === 44) throwError(state, "expected the node content, but found ','");
          let isPair = false;
          let isExplicitPair = false;
          if (ch2 === 63 && isWsOrEol(state.input.charCodeAt(state.position + 1))) {
            isPair = isExplicitPair = true;
            state.position += 1;
            skipFlowSeparationSpace(state, nodeIndent);
          }
          const entryLine = state.line;
          const entryStart = snapshotState(state);
          const keyWasRead = parseNode(state, nodeIndent, CONTEXT_FLOW_IN, false, true);
          skipFlowSeparationSpace(state, nodeIndent);
          ch2 = state.input.charCodeAt(state.position);
          if ((isMapping || isExplicitPair || state.line === entryLine) && ch2 === 58) {
            isPair = true;
            state.position++;
            skipFlowSeparationSpace(state, nodeIndent);
            if (!isMapping) {
              insertFlowPairMappingEvent(state, entryStart);
              if (!keyWasRead) addEmptyScalarEvent(state);
            } else if (!keyWasRead) addEmptyScalarEvent(state);
            if (!parseNode(state, nodeIndent, CONTEXT_FLOW_IN, false, true)) addEmptyScalarEvent(state);
            skipFlowSeparationSpace(state, nodeIndent);
            if (!isMapping) addPopEvent(state);
          } else if (isMapping && isPair) {
            if (!keyWasRead) addEmptyScalarEvent(state);
            addEmptyScalarEvent(state);
          } else if (isMapping) addEmptyScalarEvent(state);
          else if (isPair) {
            insertFlowPairMappingEvent(state, entryStart);
            if (!keyWasRead) addEmptyScalarEvent(state);
            addEmptyScalarEvent(state);
            addPopEvent(state);
          }
          ch2 = state.input.charCodeAt(state.position);
          if (ch2 === 44) {
            readNext = true;
            state.position++;
          } else readNext = false;
        }
        throwError(state, "unexpected end of the stream within a flow collection");
      }
      function readBlockSequence(state, nodeIndent, props) {
        if (state.firstTabInLine !== -1 || state.input.charCodeAt(state.position) !== 45 || !isWsOrEolOrEnd(state.input.charCodeAt(state.position + 1))) return false;
        addSequenceEvent(state, state.position, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, COLLECTION_STYLE.BLOCK);
        while (state.input.charCodeAt(state.position) === 45 && isWsOrEolOrEnd(state.input.charCodeAt(state.position + 1))) {
          if (state.firstTabInLine !== -1) {
            state.position = state.firstTabInLine;
            throwError(state, "tab characters must not be used in indentation");
          }
          const entryLine = state.line;
          state.position++;
          const hadBreak = skipSeparationSpace(state, true) > 0;
          if (state.firstTabInLine !== -1 && state.input.charCodeAt(state.position) === 45 && isWsOrEolOrEnd(state.input.charCodeAt(state.position + 1))) throwError(state, "bad indentation of a sequence entry");
          if (hadBreak && state.lineIndent <= nodeIndent) addEmptyScalarEvent(state);
          else parseNode(state, nodeIndent, CONTEXT_BLOCK_IN, false, true);
          skipSeparationSpace(state, true);
          if (state.lineIndent < nodeIndent || state.position >= state.length) break;
          if (state.lineIndent > nodeIndent) throwError(state, "bad indentation of a sequence entry");
          if (state.line === entryLine && state.input.charCodeAt(state.position) === 45 && isWsOrEolOrEnd(state.input.charCodeAt(state.position + 1))) throwError(state, "bad indentation of a sequence entry");
        }
        addPopEvent(state);
        return true;
      }
      function readBlockMapping(state, nodeIndent, flowIndent, props) {
        let atExplicitKey = false;
        let detected = false;
        let mappingOpened = false;
        let pendingExplicitKey = false;
        if (state.firstTabInLine !== -1) return false;
        let ch = state.input.charCodeAt(state.position);
        while (ch !== 0) {
          if (!atExplicitKey && state.firstTabInLine !== -1) {
            state.position = state.firstTabInLine;
            throwError(state, "tab characters must not be used in indentation");
          }
          const following = state.input.charCodeAt(state.position + 1);
          const entryLine = state.line;
          if ((ch === 63 || ch === 58) && isWsOrEolOrEnd(following)) {
            if (!mappingOpened) {
              addMappingEvent(state, state.position, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, COLLECTION_STYLE.BLOCK);
              mappingOpened = true;
            }
            if (ch === 63) {
              if (atExplicitKey) addEmptyScalarEvent(state);
              detected = true;
              atExplicitKey = true;
            } else if (atExplicitKey) atExplicitKey = false;
            else {
              addEmptyScalarEvent(state);
              detected = true;
              atExplicitKey = false;
            }
            state.position += 1;
            pendingExplicitKey = true;
          } else {
            if (atExplicitKey) {
              addEmptyScalarEvent(state);
              atExplicitKey = false;
            }
            const beforeKey = snapshotState(state);
            if (!parseNode(state, flowIndent, CONTEXT_FLOW_OUT, false, true)) break;
            if (state.line === entryLine) {
              ch = state.input.charCodeAt(state.position);
              while (isWhiteSpace(ch)) ch = state.input.charCodeAt(++state.position);
              if (ch === 58) {
                ch = state.input.charCodeAt(++state.position);
                if (!isWsOrEolOrEnd(ch)) throwError(state, "a whitespace character is expected after the key-value separator within a block mapping");
                if (!mappingOpened) {
                  state.events.splice(beforeKey.eventsLength, 0, {
                    type: EVENT_ID.MAPPING,
                    start: beforeKey.position,
                    anchorStart: props.anchorStart,
                    anchorEnd: props.anchorEnd,
                    tagStart: props.tagStart,
                    tagEnd: props.tagEnd,
                    style: COLLECTION_STYLE.BLOCK
                  });
                  mappingOpened = true;
                }
                detected = true;
                atExplicitKey = false;
                pendingExplicitKey = false;
              } else if (detected) throwError(state, "expected ':' after a mapping key");
              else {
                if (props.anchorStart !== NO_RANGE$1 || props.tagStart !== NO_RANGE$1) {
                  restoreState(state, beforeKey);
                  return false;
                }
                return true;
              }
            } else if (detected) throwError(state, "can not read a block mapping entry; a multiline key may not be an implicit key");
            else {
              if (props.anchorStart !== NO_RANGE$1 || props.tagStart !== NO_RANGE$1) {
                restoreState(state, beforeKey);
                return false;
              }
              return true;
            }
          }
          if (parseNode(state, nodeIndent, CONTEXT_BLOCK_OUT, true, pendingExplicitKey)) pendingExplicitKey = false;
          if (!atExplicitKey) {
            if (pendingExplicitKey) {
              addEmptyScalarEvent(state);
              pendingExplicitKey = false;
            }
          }
          skipSeparationSpace(state, true);
          ch = state.input.charCodeAt(state.position);
          if ((state.line === entryLine || state.lineIndent > nodeIndent) && ch !== 0) throwError(state, "bad indentation of a mapping entry");
          else if (state.lineIndent < nodeIndent) break;
        }
        if (!detected) return false;
        if (atExplicitKey) addEmptyScalarEvent(state);
        if (mappingOpened) addPopEvent(state);
        return true;
      }
      function parseNode(state, parentIndent, nodeContext, allowToSeek, allowCompact, allowPropertyMapping = true) {
        if (state.depth >= state.maxDepth) throwError(state, `nesting exceeded maxDepth (${state.maxDepth})`);
        state.depth++;
        let indentStatus = 1;
        let atNewLine = false;
        let hasContent = false;
        let propertyStart = null;
        const props = emptyProperties();
        let allowBlockScalars = nodeContext === CONTEXT_BLOCK_OUT || nodeContext === CONTEXT_BLOCK_IN;
        let allowBlockCollections = allowBlockScalars;
        const allowBlockStyles = allowBlockScalars;
        if (allowToSeek && skipSeparationSpace(state, true)) {
          atNewLine = true;
          if (state.lineIndent > parentIndent) indentStatus = 1;
          else if (state.lineIndent === parentIndent) indentStatus = 0;
          else indentStatus = -1;
        }
        if (indentStatus === 1) while (true) {
          const ch = state.input.charCodeAt(state.position);
          if (ch !== 33 && ch !== 38) break;
          if (atNewLine && indentStatus !== 1) break;
          if (atNewLine && allowBlockStyles && (props.tagStart !== NO_RANGE$1 || props.anchorStart !== NO_RANGE$1)) {
            var _state$events$fallbac;
            const fallbackState = snapshotState(state);
            const flowIndent = parentIndent + 1;
            if (readBlockMapping(state, state.position - state.lineStart, flowIndent, props) && ((_state$events$fallbac = state.events[fallbackState.eventsLength]) === null || _state$events$fallbac === void 0 ? void 0 : _state$events$fallbac.type) === EVENT_ID.MAPPING) {
              state.depth--;
              return true;
            }
            restoreState(state, fallbackState);
          }
          if (atNewLine && (ch === 33 && props.tagStart !== NO_RANGE$1 || ch === 38 && props.anchorStart !== NO_RANGE$1)) break;
          const propertyState = snapshotState(state);
          if (!readTagProperty(state, props, nodeContext === CONTEXT_FLOW_IN) && !readAnchorProperty(state, props)) break;
          if (propertyStart === null) propertyStart = propertyState;
          if (skipSeparationSpace(state, true)) {
            atNewLine = true;
            allowBlockCollections = allowBlockStyles;
            if (state.lineIndent > parentIndent) indentStatus = 1;
            else if (state.lineIndent === parentIndent) indentStatus = 0;
            else indentStatus = -1;
          } else allowBlockCollections = false;
        }
        if (allowBlockCollections) allowBlockCollections = atNewLine || allowCompact;
        if (indentStatus === 1 || nodeContext === CONTEXT_BLOCK_OUT) {
          const flowIndent = nodeContext === CONTEXT_FLOW_IN || nodeContext === CONTEXT_FLOW_OUT ? parentIndent : parentIndent + 1;
          const blockIndent = state.position - state.lineStart;
          if (indentStatus === 1) {
            if (allowBlockCollections && (readBlockSequence(state, blockIndent, props) || readBlockMapping(state, blockIndent, flowIndent, props)) || readFlowCollection(state, flowIndent, props)) hasContent = true;
            else {
              const ch = state.input.charCodeAt(state.position);
              if (propertyStart !== null && allowPropertyMapping && allowBlockStyles && !allowBlockCollections && ch !== 124 && ch !== 62) {
                var _state$events$fallbac2;
                const fallbackState = snapshotState(state);
                const propertyIndent = propertyStart.position - propertyStart.lineStart;
                restoreState(state, propertyStart);
                if (readBlockMapping(state, propertyIndent, flowIndent, emptyProperties()) && ((_state$events$fallbac2 = state.events[fallbackState.eventsLength]) === null || _state$events$fallbac2 === void 0 ? void 0 : _state$events$fallbac2.type) === EVENT_ID.MAPPING) hasContent = true;
                else restoreState(state, fallbackState);
              }
              if (!hasContent && (allowBlockScalars && readBlockScalar(state, flowIndent, props) || readSingleQuotedScalar(state, flowIndent, props) || readDoubleQuotedScalar(state, flowIndent, props) || readAlias(state, props) || readPlainScalar(state, flowIndent, nodeContext, props))) hasContent = true;
            }
          } else if (indentStatus === 0) hasContent = allowBlockCollections && readBlockSequence(state, blockIndent, props);
        }
        allowBlockScalars = allowBlockScalars && !hasContent;
        if (!hasContent && (props.anchorStart !== NO_RANGE$1 || props.tagStart !== NO_RANGE$1 || allowBlockScalars)) {
          addScalarEvent(state, NO_RANGE$1, NO_RANGE$1, props.anchorStart, props.anchorEnd, props.tagStart, props.tagEnd, SCALAR_STYLE.PLAIN);
          hasContent = true;
        }
        state.depth--;
        return hasContent || props.anchorStart !== NO_RANGE$1 || props.tagStart !== NO_RANGE$1;
      }
      function readDirective(state) {
        if (state.lineIndent > 0 || state.input.charCodeAt(state.position) !== 37) return false;
        state.position++;
        const nameStart = state.position;
        while (state.input.charCodeAt(state.position) !== 0 && !isWsOrEol(state.input.charCodeAt(state.position))) state.position++;
        const name = state.input.slice(nameStart, state.position);
        const args = [];
        if (name.length === 0) throwError(state, "directive name must not be less than one character in length");
        while (state.input.charCodeAt(state.position) !== 0 && !isEol(state.input.charCodeAt(state.position))) {
          while (isWhiteSpace(state.input.charCodeAt(state.position))) state.position++;
          if (state.input.charCodeAt(state.position) === 35 || isEol(state.input.charCodeAt(state.position)) || state.input.charCodeAt(state.position) === 0) break;
          const start = state.position;
          while (state.input.charCodeAt(state.position) !== 0 && !isWsOrEol(state.input.charCodeAt(state.position))) state.position++;
          args.push(state.input.slice(start, state.position));
        }
        if (isEol(state.input.charCodeAt(state.position))) consumeLineBreak(state);
        if (name === "YAML") {
          if (state.directives.some((directive) => directive.kind === "yaml")) throwError(state, "duplication of %YAML directive");
          if (args.length !== 1) throwError(state, "YAML directive accepts exactly one argument");
          const match = /^([0-9]+)\.([0-9]+)$/.exec(args[0]);
          if (match === null) throwError(state, "ill-formed argument of the YAML directive");
          if (parseInt(match[1], 10) !== 1) throwError(state, "unacceptable YAML version of the document");
          state.directives.push({
            kind: "yaml",
            version: args[0]
          });
        } else if (name === "TAG") {
          if (args.length !== 2) throwError(state, "TAG directive accepts exactly two arguments");
          const [handle, prefix] = args;
          if (!PATTERN_TAG_HANDLE.test(handle)) throwError(state, "ill-formed tag handle (first argument) of the TAG directive");
          if (HAS_OWN.call(state.tagHandlers, handle)) throwError(state, `there is a previously declared suffix for "${handle}" tag handle`);
          if (!PATTERN_TAG_PREFIX.test(prefix)) throwError(state, "ill-formed tag prefix (second argument) of the TAG directive");
          state.tagHandlers[handle] = prefix;
          state.directives.push({
            kind: "tag",
            handle,
            prefix
          });
        }
        return true;
      }
      function readDocument(state) {
        state.directives = [];
        state.tagHandlers = /* @__PURE__ */ Object.create(null);
        let hasDirectives = false;
        skipSeparationSpace(state, true);
        while (readDirective(state)) {
          hasDirectives = true;
          skipSeparationSpace(state, true);
        }
        let explicitStart = false;
        let explicitEnd = false;
        let allowCompact = true;
        if (state.lineIndent === 0 && state.input.charCodeAt(state.position) === 45 && state.input.charCodeAt(state.position + 1) === 45 && state.input.charCodeAt(state.position + 2) === 45 && isWsOrEolOrEnd(state.input.charCodeAt(state.position + 3))) {
          explicitStart = true;
          const markerLine = state.line;
          state.position += 3;
          skipSeparationSpace(state, true);
          allowCompact = state.line > markerLine;
        } else if (hasDirectives) throwError(state, "directives end mark is expected");
        const documentEventIndex = state.events.length;
        if (!explicitStart && state.position === state.lineStart && state.input.charCodeAt(state.position) === 46 && testDocumentSeparator(state)) {
          const markerLine = state.line;
          state.position += 3;
          skipSeparationSpace(state, true);
          if (state.line === markerLine && state.position < state.length) throwError(state, "end of the stream or a document separator is expected");
          return;
        }
        addDocumentEvent(state, explicitStart, false);
        if (!parseNode(state, state.lineIndent - 1, CONTEXT_BLOCK_OUT, false, allowCompact, allowCompact)) addEmptyScalarEvent(state);
        skipSeparationSpace(state, true);
        if (state.position === state.lineStart && testDocumentSeparator(state)) {
          explicitEnd = state.input.charCodeAt(state.position) === 46;
          if (explicitEnd) {
            const markerLine = state.line;
            state.position += 3;
            skipSeparationSpace(state, true);
            if (state.line === markerLine && state.position < state.length) throwError(state, "end of the stream or a document separator is expected");
          }
        }
        const documentEvent = state.events[documentEventIndex];
        if ((documentEvent === null || documentEvent === void 0 ? void 0 : documentEvent.type) === EVENT_ID.DOCUMENT) documentEvent.explicitEnd = explicitEnd;
        addPopEvent(state);
        if (!explicitEnd && state.position < state.length && !testDocumentBoundary(state)) throwError(state, "end of the stream or a document separator is expected");
      }
      function parseEvents(input, options) {
        const length = input.length;
        const state = _objectSpread2(_objectSpread2(_objectSpread2({}, DEFAULT_PARSER_OPTIONS), options), {}, {
          input: `${input}\0`,
          length,
          position: 0,
          line: 0,
          lineStart: 0,
          lineIndent: 0,
          firstTabInLine: -1,
          depth: 0,
          directives: [],
          tagHandlers: /* @__PURE__ */ Object.create(null),
          events: []
        });
        const nullpos = input.indexOf("\0");
        if (nullpos !== -1) YAMLException.throwAt(input, nullpos, "null byte is not allowed in input", state.filename);
        while (state.position < state.length) {
          skipByteOrderMark(state);
          skipSeparationSpace(state, true);
          if (state.position >= state.length) break;
          const documentStart = state.position;
          readDocument(state);
          if (state.position === documentStart)
            throwError(state, "can not read a document");
        }
        return state.events;
      }
      var DEFAULT_LOAD_OPTIONS = _objectSpread2(_objectSpread2({}, DEFAULT_PARSER_OPTIONS), DEFAULT_CONSTRUCTOR_OPTIONS);
      function loadDocuments(input, options = {}) {
        const opts = _objectSpread2(_objectSpread2({}, DEFAULT_LOAD_OPTIONS), options);
        const source = String(input);
        const PARSER_OPT_KEYS = Object.keys(DEFAULT_PARSER_OPTIONS);
        const CONSTRUCTOR_OPT_KEYS = Object.keys(DEFAULT_CONSTRUCTOR_OPTIONS);
        return constructFromEvents(parseEvents(source, pick(opts, PARSER_OPT_KEYS)), _objectSpread2(_objectSpread2({}, pick(opts, CONSTRUCTOR_OPT_KEYS)), {}, { source }));
      }
      function loadAll(input, iteratorOrOptions, options) {
        let iterator = null;
        if (typeof iteratorOrOptions === "function") iterator = iteratorOrOptions;
        else if (iteratorOrOptions !== null && typeof iteratorOrOptions === "object") options = iteratorOrOptions;
        const documents = loadDocuments(input, options);
        if (iterator === null) return documents;
        for (const document of documents) iterator(document);
      }
      function load(input, options) {
        const documents = loadDocuments(input, options);
        if (documents.length === 0) throw new YAMLException("expected a document, but the input is empty");
        if (documents.length === 1) return documents[0];
        throw new YAMLException("expected a single document in the stream, but found more");
      }
      var INVALID = /* @__PURE__ */ Symbol("INVALID");
      function buildRepresentTypes(schema) {
        const defaultTags = new Set([
          schema.defaultScalarTag,
          schema.defaultSequenceTag,
          schema.defaultMappingTag
        ].filter((t) => t !== void 0));
        const implicitScalars = schema.implicitScalarTags;
        const explicitTags = schema.tags.filter((t) => !(t.nodeKind === "scalar" && t.implicit) && !defaultTags.has(t));
        const defaultTagsLast = schema.tags.filter((t) => defaultTags.has(t));
        return [
          ...implicitScalars.map((tag) => ({
            tag,
            implicitTag: true
          })),
          ...explicitTags.map((tag) => ({
            tag,
            implicitTag: false
          })),
          ...defaultTagsLast.map((tag) => ({
            tag,
            implicitTag: true
          }))
        ];
      }
      function matchTag(state, object) {
        for (let index = 0, length = state.representTypes.length; index < length; index += 1) {
          const { tag, implicitTag } = state.representTypes[index];
          if (tag.identify(object)) {
            let tagName;
            if (tag.matchByTagPrefix) tagName = tag.representTagName(object);
            else tagName = tag.tagName;
            return {
              tag,
              tagName,
              implicitTag
            };
          }
        }
        return null;
      }
      function build(state, object) {
        if (!state.noRefs && object !== null && typeof object === "object") {
          const existing = state.refs.get(object);
          if (existing) {
            if (existing.anchor === void 0) existing.anchor = `ref_${state.refCounter++}`;
            return {
              kind: "alias",
              anchor: existing.anchor
            };
          }
        }
        const matched = matchTag(state, object);
        if (!matched) {
          if (object === void 0) return INVALID;
          if (state.skipInvalid) return INVALID;
          throw new YAMLException(`unacceptable kind of an object to dump ${Object.prototype.toString.call(object)}`);
        }
        const { tag, tagName, implicitTag } = matched;
        const nodeTagName = implicitTag ? tagName : tagNameShort(tagName);
        if (tag.nodeKind === "scalar") return {
          kind: "scalar",
          tag: nodeTagName,
          tagged: !implicitTag,
          style: SCALAR_STYLE.PLAIN,
          value: tag.represent(object)
        };
        if (tag.nodeKind === "sequence") {
          const container = tag.represent(object);
          const node2 = {
            kind: "sequence",
            tag: nodeTagName,
            tagged: !implicitTag,
            style: COLLECTION_STYLE.BLOCK,
            items: []
          };
          if (!state.noRefs) state.refs.set(object, node2);
          for (let index = 0, length = container.length; index < length; index += 1) {
            let item = build(state, container[index]);
            if (item === INVALID && container[index] === void 0) item = build(state, null);
            if (item === INVALID) continue;
            node2.items.push(item);
          }
          return node2;
        }
        const map = tag.represent(object);
        const node = {
          kind: "mapping",
          tag: nodeTagName,
          tagged: !implicitTag,
          style: COLLECTION_STYLE.BLOCK,
          items: []
        };
        if (!state.noRefs) state.refs.set(object, node);
        for (const [objectKey, objectValue] of map) {
          const key = build(state, objectKey);
          if (key === INVALID) continue;
          const value = build(state, objectValue);
          if (value === INVALID) continue;
          node.items.push({
            key,
            value
          });
        }
        return node;
      }
      function jsToAst(input, schema, options = {}) {
        var _options$noRefs, _options$skipInvalid;
        const root = build({
          representTypes: buildRepresentTypes(schema),
          noRefs: (_options$noRefs = options.noRefs) !== null && _options$noRefs !== void 0 ? _options$noRefs : false,
          skipInvalid: (_options$skipInvalid = options.skipInvalid) !== null && _options$skipInvalid !== void 0 ? _options$skipInvalid : false,
          refs: /* @__PURE__ */ new Map(),
          refCounter: 0
        }, input);
        return [{
          contents: root === INVALID ? null : root,
          directives: []
        }];
      }
      var VISIT_BREAK = /* @__PURE__ */ Symbol("visit:break");
      var VISIT_SKIP = /* @__PURE__ */ Symbol("visit:skip");
      function visitNode(node, visitor, ctx) {
        const control = visitor(node, ctx);
        if (control === VISIT_BREAK) return true;
        if (control === VISIT_SKIP) return false;
        const depth = ctx.depth + 1;
        switch (node.kind) {
          case "sequence":
            for (const item of node.items) if (visitNode(item, visitor, {
              depth,
              parent: node,
              isKey: false
            })) return true;
            break;
          case "mapping":
            for (const { key, value } of node.items) {
              if (visitNode(key, visitor, {
                depth,
                parent: node,
                isKey: true
              })) return true;
              if (visitNode(value, visitor, {
                depth,
                parent: node,
                isKey: false
              })) return true;
            }
        }
        return false;
      }
      function visit(documents, visitor) {
        for (const doc of documents) if (doc.contents && visitNode(doc.contents, visitor, {
          depth: 0,
          parent: null,
          isKey: false
        })) return;
      }
      function hasBit(mask, bit) {
        return (mask & 1 << bit) !== 0;
      }
      var DEFAULT_SCALAR_STYLE_RULES = {
        applyQuoteFlowKeysOption,
        doubleQuoteForInvisibles,
        doubleQuoteWhitespaceOnly,
        applyForceQuotesOption,
        tryLongOrMultilineAsBlock,
        forbidRootBlockScalarWithIndentIndicator,
        quoteInvalidPlain,
        fallbackToDoubleQuoted
      };
      function _preferredQuotedStyle(layout) {
        if (layout.presenterOptions.quoteStyle === "single" && hasBit(layout.allowedStylesMask, SCALAR_STYLE.SINGLE_QUOTED)) return SCALAR_STYLE.SINGLE_QUOTED;
        return SCALAR_STYLE.DOUBLE_QUOTED;
      }
      function applyQuoteFlowKeysOption(layout) {
        if (!layout.presenterOptions.quoteFlowKeys) return;
        if (!layout.isKey || !layout.flowOnly || layout.style !== SCALAR_STYLE.PLAIN) return;
        layout.style = SCALAR_STYLE.DOUBLE_QUOTED;
      }
      function doubleQuoteForInvisibles(layout) {
        if (layout.style === SCALAR_STYLE.PLAIN && /[\t\x7F-\xA0\u2028\u2029\uFEFF\uFFFE\uFFFF]/.test(layout.node.value)) layout.style = SCALAR_STYLE.DOUBLE_QUOTED;
      }
      function doubleQuoteWhitespaceOnly(layout) {
        if (layout.style === SCALAR_STYLE.PLAIN && /^\s+$/.test(layout.node.value)) layout.style = SCALAR_STYLE.DOUBLE_QUOTED;
      }
      function applyForceQuotesOption(layout) {
        if (!layout.presenterOptions.forceQuotes) return;
        if (layout.isKey || layout.style !== SCALAR_STYLE.PLAIN) return;
        if (layout.node.tag !== layout.presenterOptions.schema.defaultScalarTag.tagName) return;
        layout.style = layout.node.value.includes("\n") ? SCALAR_STYLE.DOUBLE_QUOTED : _preferredQuotedStyle(layout);
      }
      function tryLongOrMultilineAsBlock(layout) {
        if (layout.style !== SCALAR_STYLE.PLAIN || layout.isKey) return;
        const value = layout.node.value;
        const multiline = value.indexOf("\n") !== -1;
        if (!hasBit(layout.allowedStylesMask, SCALAR_STYLE.LITERAL_BLOCK)) {
          if (multiline) layout.style = SCALAR_STYLE.DOUBLE_QUOTED;
          return;
        }
        const w = layout.presenterOptions.lineWidth;
        if (w === -1) {
          if (multiline) layout.style = SCALAR_STYLE.LITERAL_BLOCK;
          return;
        }
        const availableWidth = Math.max(Math.min(w, 40), w - layout.shiftOfContent);
        let position = 0;
        let shouldFold = false;
        while (position <= value.length) {
          let lineEnd = value.length;
          const nextLineBreak = value.indexOf("\n", position);
          if (nextLineBreak !== -1) lineEnd = nextLineBreak;
          const line = value.slice(position, lineEnd);
          if (line.length > availableWidth && line[0] !== " " && / [^ \t]/.test(line)) shouldFold = true;
          if (nextLineBreak === -1) break;
          position = nextLineBreak + 1;
        }
        if (shouldFold) layout.style = SCALAR_STYLE.FOLDED_BLOCK;
        else if (multiline) layout.style = SCALAR_STYLE.LITERAL_BLOCK;
      }
      function forbidRootBlockScalarWithIndentIndicator(layout) {
        if (layout.parent !== null) return;
        if (layout.style !== SCALAR_STYLE.LITERAL_BLOCK && layout.style !== SCALAR_STYLE.FOLDED_BLOCK) return;
        if (/^\n* /.test(layout.node.value)) layout.style = SCALAR_STYLE.DOUBLE_QUOTED;
      }
      function quoteInvalidPlain(layout) {
        if (layout.style === SCALAR_STYLE.PLAIN && !hasBit(layout.allowedStylesMask, SCALAR_STYLE.PLAIN)) layout.style = _preferredQuotedStyle(layout);
      }
      function fallbackToDoubleQuoted(layout) {
        if (!hasBit(layout.allowedStylesMask, layout.style)) layout.style = SCALAR_STYLE.DOUBLE_QUOTED;
      }
      function setBit(mask, bit) {
        return mask | 1 << bit;
      }
      var SRC_C_PRINTABLE = "[\\x09\\x0A\\x0D\\x20-\\x7E\\x85\\xA0-\\uD7FF\\uE000-\\uFFFD\\u{10000}-\\u{10FFFF}]";
      var SRC_B_CHAR = "[\\n\\r]";
      var SRC_C_BYTE_ORDER_MARK = "\\uFEFF";
      var SRC_S_WHITE = "[ \\t]";
      var SRC_NB_CHAR = `(?:(?!(?:${SRC_B_CHAR}|${SRC_C_BYTE_ORDER_MARK}))${SRC_C_PRINTABLE})`;
      var SRC_NS_CHAR = `(?:(?!${SRC_S_WHITE})${SRC_NB_CHAR})`;
      var SRC_NB_JSON = "[\\x09\\x20-\\uD7FF\\uE000-\\uFFFF\\u{10000}-\\u{10FFFF}]";
      var SRC_C_INDICATOR = "[-?:,\\[\\]{}#&*!|>'\"%@`]";
      var SRC_C_FLOW_INDICATOR = "[,\\[\\]{}]";
      var SRC_NS_PLAIN_SAFE_FLOW_OUT = SRC_NS_CHAR;
      var SRC_NS_PLAIN_SAFE_FLOW_IN = `(?:(?!${SRC_C_FLOW_INDICATOR})${SRC_NS_CHAR})`;
      var SRC_NS_PLAIN_FIRST_FLOW_OUT = `(?:(?:(?!${SRC_C_INDICATOR})${SRC_NS_CHAR})|[?:-](?=${SRC_NS_PLAIN_SAFE_FLOW_OUT}))`;
      var SRC_NS_PLAIN_FIRST_FLOW_IN = `(?:(?:(?!${SRC_C_INDICATOR})${SRC_NS_CHAR})|[?:-](?=${SRC_NS_PLAIN_SAFE_FLOW_IN}))`;
      var SRC_NS_PLAIN_CHAR_FLOW_OUT = `(?:(?:(?![:#])${SRC_NS_PLAIN_SAFE_FLOW_OUT})|:(?=${SRC_NS_PLAIN_SAFE_FLOW_OUT}))#*`;
      var SRC_NS_PLAIN_CHAR_FLOW_IN = `(?:(?:(?![:#])${SRC_NS_PLAIN_SAFE_FLOW_IN})|:(?=${SRC_NS_PLAIN_SAFE_FLOW_IN}))#*`;
      var SRC_NB_NS_PLAIN_IN_LINE_FLOW_OUT = `(?:${SRC_S_WHITE}*${SRC_NS_PLAIN_CHAR_FLOW_OUT})*`;
      var SRC_NB_NS_PLAIN_IN_LINE_FLOW_IN = `(?:${SRC_S_WHITE}*${SRC_NS_PLAIN_CHAR_FLOW_IN})*`;
      var SRC_NS_PLAIN_ONE_LINE_FLOW_OUT = `${SRC_NS_PLAIN_FIRST_FLOW_OUT}#*${SRC_NB_NS_PLAIN_IN_LINE_FLOW_OUT}`;
      var SRC_NS_PLAIN_ONE_LINE_FLOW_IN = `${SRC_NS_PLAIN_FIRST_FLOW_IN}#*${SRC_NB_NS_PLAIN_IN_LINE_FLOW_IN}`;
      var SRC_NS_PLAIN_ONE_LINE_BLOCK_KEY = SRC_NS_PLAIN_ONE_LINE_FLOW_OUT;
      var SRC_NS_PLAIN_ONE_LINE_FLOW_KEY = SRC_NS_PLAIN_ONE_LINE_FLOW_IN;
      var SRC_S_NS_PLAIN_NEXT_LINE_FLOW_OUT = `\\n+${SRC_NS_PLAIN_CHAR_FLOW_OUT}${SRC_NB_NS_PLAIN_IN_LINE_FLOW_OUT}`;
      var SRC_S_NS_PLAIN_NEXT_LINE_FLOW_IN = `\\n+${SRC_NS_PLAIN_CHAR_FLOW_IN}${SRC_NB_NS_PLAIN_IN_LINE_FLOW_IN}`;
      var SRC_NS_PLAIN_MULTI_LINE_FLOW_OUT = `${SRC_NS_PLAIN_ONE_LINE_FLOW_OUT}(?:${SRC_S_NS_PLAIN_NEXT_LINE_FLOW_OUT})*`;
      var SRC_NS_PLAIN_MULTI_LINE_FLOW_IN = `${SRC_NS_PLAIN_ONE_LINE_FLOW_IN}(?:${SRC_S_NS_PLAIN_NEXT_LINE_FLOW_IN})*`;
      var NS_PLAIN_FLOW_OUT = new RegExp(`^(?:${SRC_NS_PLAIN_MULTI_LINE_FLOW_OUT})$`, "u");
      var NS_PLAIN_FLOW_IN = new RegExp(`^(?:${SRC_NS_PLAIN_MULTI_LINE_FLOW_IN})$`, "u");
      var NS_PLAIN_BLOCK_KEY = new RegExp(`^(?:${SRC_NS_PLAIN_ONE_LINE_BLOCK_KEY})$`, "u");
      var NS_PLAIN_FLOW_KEY = new RegExp(`^(?:${SRC_NS_PLAIN_ONE_LINE_FLOW_KEY})$`, "u");
      var NB_SINGLE_ONE_LINE = new RegExp(`^(?:${SRC_NB_JSON})*$`, "u");
      var NB_SINGLE_MULTI_LINE = new RegExp(`^(?:${SRC_NB_JSON}|\\n)*$`, "u");
      var BLOCK_SCALAR_CONTENT = new RegExp(`^(?:${SRC_NB_CHAR}|\\n)*$`, "u");
      var C_FORBIDDEN_FIRST_LINE = /^(?:---|\.\.\.)(?=$|[ \t\n\r])/;
      var C_FORBIDDEN_CONTENT = /^(?:---|\.\.\.)(?=$|[ \t\n\r])/m;
      function canUsePlain(layout) {
        const str = layout.node.value;
        if (str === "" && !layout.node.tagged && layout.node.tag === layout.presenterOptions.schema.defaultScalarTag.tagName) return false;
        if (str !== "") {
          if (!(layout.isKey ? layout.flowOnly ? NS_PLAIN_FLOW_KEY : NS_PLAIN_BLOCK_KEY : layout.flowOnly ? NS_PLAIN_FLOW_IN : NS_PLAIN_FLOW_OUT).test(str)) return false;
          if (layout.shiftOfFirstLine === 0 && C_FORBIDDEN_FIRST_LINE.test(str)) return false;
          if (layout.shiftOfContent === 0) {
            const firstLineBreak = str.indexOf("\n");
            if (firstLineBreak !== -1) {
              const content = str.slice(firstLineBreak + 1);
              if (C_FORBIDDEN_CONTENT.test(content)) return false;
            }
          }
        }
        const resolvedTag = layout.presenterOptions.schema.checkImplicitScalarTag(str).tagName;
        if (!layout.node.tagged && resolvedTag !== layout.node.tag) return false;
        if (!layout.node.tagged && str === "=" && resolvedTag === layout.presenterOptions.schema.defaultScalarTag.tagName) return false;
        return true;
      }
      function canUseSingleQuoted(layout) {
        const str = layout.node.value;
        if (!(layout.isKey ? NB_SINGLE_ONE_LINE : NB_SINGLE_MULTI_LINE).test(str)) return false;
        if (/[ \t]\n|\n[ \t]/.test(str)) return false;
        if (!layout.isKey && layout.shiftOfContent === 0) {
          const firstLineBreak = str.indexOf("\n");
          if (firstLineBreak !== -1 && C_FORBIDDEN_CONTENT.test(str.slice(firstLineBreak + 1))) return false;
        }
        return true;
      }
      function canUseBlock(layout) {
        if (layout.flowOnly || !BLOCK_SCALAR_CONTENT.test(layout.node.value)) return false;
        const contentIndent = layout.shiftOfContent - layout.shiftOfParent;
        if (contentIndent < 1) return false;
        if (contentIndent > 9 && /^\n* /.test(layout.node.value)) return false;
        if (layout.shiftOfContent === 0 && C_FORBIDDEN_CONTENT.test(layout.node.value)) return false;
        return true;
      }
      function detectAllowedStyles(layout) {
        let mask = setBit(0, SCALAR_STYLE.DOUBLE_QUOTED);
        if (canUsePlain(layout)) mask = setBit(mask, SCALAR_STYLE.PLAIN);
        if (canUseSingleQuoted(layout)) mask = setBit(mask, SCALAR_STYLE.SINGLE_QUOTED);
        if (canUseBlock(layout)) mask = setBit(setBit(mask, SCALAR_STYLE.LITERAL_BLOCK), SCALAR_STYLE.FOLDED_BLOCK);
        layout.allowedStylesMask = mask;
      }
      function renderScalar(layout) {
        switch (layout.style) {
          case SCALAR_STYLE.PLAIN:
            return renderPlain(layout);
          case SCALAR_STYLE.SINGLE_QUOTED:
            return renderSingleQuoted(layout);
          case SCALAR_STYLE.LITERAL_BLOCK:
            return renderLiteralBlock(layout);
          case SCALAR_STYLE.FOLDED_BLOCK:
            return renderFoldedBlock(layout);
          case SCALAR_STYLE.DOUBLE_QUOTED:
            return renderDoubleQuoted(layout);
        }
      }
      function renderPlain(layout) {
        return encodeFlowBreaks(layout.node.value, layout.shiftOfContent);
      }
      function renderSingleQuoted(layout) {
        return `'${encodeFlowBreaks(layout.node.value, layout.shiftOfContent).replace(/'/g, "''")}'`;
      }
      function renderLiteralBlock(layout) {
        const value = layout.node.value;
        return "|" + blockHeader(value, layout.shiftOfParent, layout.shiftOfContent) + dropEndingNewline(indentString(value, layout.shiftOfContent));
      }
      function renderFoldedBlock(layout) {
        const value = layout.node.value;
        const w = layout.presenterOptions.lineWidth;
        let availableWidth = Infinity;
        if (w !== -1) availableWidth = Math.max(Math.min(w, 40), w - layout.shiftOfContent);
        return ">" + blockHeader(value, layout.shiftOfParent, layout.shiftOfContent) + dropEndingNewline(indentString(foldBlockScalar(value, availableWidth), layout.shiftOfContent));
      }
      function renderDoubleQuoted(layout) {
        return `"${escapeString(layout.node.value)}"`;
      }
      function encodeFlowBreaks(string, shiftOfContent) {
        let nextLF = string.indexOf("\n");
        if (nextLF === -1) return string;
        const pad = " ".repeat(shiftOfContent);
        let result = string.slice(0, nextLF);
        const lineRe = /(\n+)([^\n]*)/g;
        lineRe.lastIndex = nextLF;
        let match;
        while (match = lineRe.exec(string)) {
          const breaks = match[1].length;
          const line = match[2];
          result += "\n".repeat(breaks + 1) + pad + line;
        }
        return result;
      }
      function indentString(string, spaces) {
        const indent = " ".repeat(spaces);
        let position = 0;
        let result = "";
        const length = string.length;
        while (position < length) {
          let line;
          const next = string.indexOf("\n", position);
          if (next === -1) {
            line = string.slice(position);
            position = length;
          } else {
            line = string.slice(position, next + 1);
            position = next + 1;
          }
          if (line.length && line !== "\n") result += indent;
          result += line;
        }
        return result;
      }
      function needIndentIndicator(string) {
        return /^\n* /.test(string);
      }
      function blockHeader(string, shiftOfParent, shiftOfContent) {
        const indentIndicator = needIndentIndicator(string) ? String(shiftOfContent - shiftOfParent) : "";
        const clip = string[string.length - 1] === "\n";
        return `${indentIndicator}${clip && (string[string.length - 2] === "\n" || string === "\n") ? "+" : clip ? "" : "-"}
`;
      }
      function dropEndingNewline(string) {
        return string[string.length - 1] === "\n" ? string.slice(0, -1) : string;
      }
      function isMoreIndented(char) {
        return char === " " || char === "	";
      }
      function foldLine(line, width) {
        if (line === "" || isMoreIndented(line[0])) return line;
        const breakRe = / [^ \t]/g;
        let match;
        let start = 0;
        let end;
        let curr = 0;
        let next = 0;
        let result = "";
        while (match = breakRe.exec(line)) {
          next = match.index;
          if (next - start > width) {
            end = curr > start ? curr : next;
            result += `
${line.slice(start, end)}`;
            start = end + 1;
          }
          curr = next;
        }
        result += "\n";
        if (line.length - start > width && curr > start) result += `${line.slice(start, curr)}
${line.slice(curr + 1)}`;
        else result += line.slice(start);
        return result.slice(1);
      }
      function foldBlockScalar(string, width) {
        const lineRe = /(\n+)([^\n]*)/g;
        let nextLF = string.indexOf("\n");
        if (nextLF === -1) nextLF = string.length;
        lineRe.lastIndex = nextLF;
        let result = foldLine(string.slice(0, nextLF), width);
        let prevMoreIndented = string[0] === "\n" || isMoreIndented(string[0]);
        let moreIndented;
        let match;
        while (match = lineRe.exec(string)) {
          const prefix = match[1];
          const line = match[2];
          moreIndented = line !== "" && isMoreIndented(line[0]);
          result += prefix + (!prevMoreIndented && !moreIndented && line !== "" ? "\n" : "") + foldLine(line, width);
          prevMoreIndented = moreIndented;
        }
        return result;
      }
      var CHARACTERS_TO_ESCAPE = /["\\\x00-\x1F\x7F-\xA0\u2028\u2029\uD800-\uDFFF\uFEFF\uFFFE\uFFFF]/gu;
      function escapeCharacter(character) {
        switch (character) {
          case "\0":
            return "\\0";
          case "\x07":
            return "\\a";
          case "\b":
            return "\\b";
          case "	":
            return "\\t";
          case "\n":
            return "\\n";
          case "\v":
            return "\\v";
          case "\f":
            return "\\f";
          case "\r":
            return "\\r";
          case "\x1B":
            return "\\e";
          case '"':
            return '\\"';
          case "\\":
            return "\\\\";
          case "\x85":
            return "\\N";
          case "\xA0":
            return "\\_";
          case "\u2028":
            return "\\L";
          case "\u2029":
            return "\\P";
        }
        const code = character.charCodeAt(0);
        const hex = code.toString(16).toUpperCase();
        if (code <= 255) return `\\x${"0".repeat(2 - hex.length)}${hex}`;
        return `\\u${"0".repeat(4 - hex.length)}${hex}`;
      }
      function escapeString(string) {
        return string.replace(CHARACTERS_TO_ESCAPE, escapeCharacter);
      }
      var CHAR_LINE_FEED = 10;
      var DEFAULT_PRESENTER_OPTIONS = {
        indent: 2,
        seqNoIndent: false,
        seqInlineFirst: true,
        lineWidth: 80,
        flowBracketPadding: false,
        flowSkipCommaSpace: false,
        flowSkipColonSpace: false,
        quoteFlowKeys: false,
        quoteStyle: "single",
        forceQuotes: false,
        scalarStyleRules: Object.keys(DEFAULT_SCALAR_STYLE_RULES).map((name) => Reflect.get(DEFAULT_SCALAR_STYLE_RULES, name)),
        tagBeforeAnchor: false
      };
      function nodeTagShort(node) {
        return node.tagged ? node.tag : tagNameShort(node.tag);
      }
      function createPresenterState(options) {
        const opts = _objectSpread2(_objectSpread2({}, DEFAULT_PRESENTER_OPTIONS), options);
        if (opts.flowSkipColonSpace) opts.quoteFlowKeys = true;
        return _objectSpread2(_objectSpread2({}, opts), {}, {
          defaultScalarTagName: opts.schema.defaultScalarTag.tagName,
          openEnded: false
        });
      }
      function generateNextLine(state, level) {
        return `
${" ".repeat(state.indent * level)}`;
      }
      function scalarLayout(state, node, parent, level, isKey, flowOnly) {
        return {
          node,
          parent,
          level,
          isKey,
          flowOnly,
          shiftOfParent: level === 0 ? -1 : state.indent * (level - 1),
          shiftOfContent: state.indent * Math.max(1, level),
          shiftOfFirstLine: isKey && !flowOnly ? state.indent * (level - 1) : level === 0 ? 0 : state.indent * level,
          presenterOptions: state,
          allowedStylesMask: 0,
          style: node.style
        };
      }
      function writeFlowSequence(state, level, node) {
        let result = "";
        for (let index = 0, length = node.items.length; index < length; index += 1) {
          const item = writeNode(state, level, node.items[index], node, {}).text;
          if (index > 0) result += `,${!state.flowSkipCommaSpace ? " " : ""}`;
          result += item;
        }
        const pad = state.flowBracketPadding && node.items.length > 0 ? " " : "";
        return `[${pad}${result}${pad}]`;
      }
      function writeBlockSequence(state, level, node, compact) {
        let result = "";
        for (let index = 0, length = node.items.length; index < length; index += 1) {
          const item = writeNode(state, level + 1, node.items[index], node, {
            block: true,
            compact: state.seqInlineFirst,
            isblockseq: true
          }).text;
          if (!compact || result !== "") result += generateNextLine(state, level);
          if (item === "" || CHAR_LINE_FEED === item.charCodeAt(0)) result += "-";
          else result += "- ";
          result += item;
        }
        return result;
      }
      function writeFlowMapping(state, level, node) {
        let result = "";
        for (const { key, value } of node.items) {
          let pairBuffer = "";
          if (result !== "") pairBuffer += `,${!state.flowSkipCommaSpace ? " " : ""}`;
          const keyRender = writeNode(state, level, key, node, { iskey: true });
          const keyText = keyRender.text;
          const valueText = writeNode(state, level, value, node, {}).text;
          const sep = state.flowSkipColonSpace || valueText === "" ? "" : " ";
          const keyIsBareProps = key.kind === "scalar" && keyRender.noBody && (key.tagged || key.anchor !== void 0);
          const keyColonSep = key.kind === "alias" || keyIsBareProps ? " " : "";
          pairBuffer += `${keyText}${keyColonSep}:${sep}${valueText}`;
          result += pairBuffer;
        }
        const pad = state.flowBracketPadding && result !== "" ? " " : "";
        return `{${pad}${result}${pad}}`;
      }
      function writeBlockMapping(state, level, node, compact) {
        let result = "";
        for (let index = 0, length = node.items.length; index < length; index += 1) {
          let pairBuffer = "";
          if (!compact || result !== "") pairBuffer += generateNextLine(state, level);
          const { key, value } = node.items[index];
          const keyIsBlock = (key.kind === "mapping" || key.kind === "sequence") && key.style === COLLECTION_STYLE.BLOCK && key.items.length !== 0 || key.kind === "scalar" && (key.style === SCALAR_STYLE.LITERAL_BLOCK || key.style === SCALAR_STYLE.FOLDED_BLOCK);
          const keyRender = keyIsBlock ? writeNode(state, level + 1, key, node, {
            block: true,
            compact: true,
            isblockseq: !cannotBeCompact(state, key, level + 1)
          }) : writeNode(state, level + 1, key, node, {
            block: true,
            compact: true,
            iskey: true
          });
          const keyText = keyRender.text;
          const keyHasLineBreak = key.kind === "scalar" && key.value.indexOf("\n") !== -1;
          const keyIsTooLong = keyText.length > 1024 && /^[\s\S]{1025}/u.test(keyText);
          const explicitPair = keyIsBlock || keyHasLineBreak || keyIsTooLong;
          if (explicitPair) {
            if (keyText && CHAR_LINE_FEED === keyText.charCodeAt(0)) pairBuffer += "?";
            else pairBuffer += "? ";
          }
          pairBuffer += keyText;
          if (explicitPair) pairBuffer += generateNextLine(state, level);
          const valueText = writeNode(state, level + 1, value, node, {
            block: true,
            compact: explicitPair,
            isblockseq: explicitPair && !cannotBeCompact(state, value, level + 1)
          }).text;
          const keyIsBareProps = key.kind === "scalar" && keyRender.noBody && (key.tagged || key.anchor !== void 0);
          const keyColonSep = !explicitPair && (key.kind === "alias" || keyIsBareProps) ? " " : "";
          if (valueText === "" || CHAR_LINE_FEED === valueText.charCodeAt(0)) pairBuffer += `${keyColonSep}:`;
          else pairBuffer += `${keyColonSep}: `;
          pairBuffer += valueText;
          result += pairBuffer;
        }
        return result;
      }
      function cannotBeCompact(state, node, level) {
        if (node.kind === "alias") return true;
        return node.tagged || node.anchor !== void 0 || state.indent < 2 && level > 0;
      }
      function writeNode(state, level, node, parent, ctx) {
        var _ctx$compact;
        if (node.kind === "alias") {
          state.openEnded = false;
          return {
            text: `*${node.anchor}`,
            noBody: false
          };
        }
        const { block = false, iskey = false, isblockseq = false } = ctx;
        let compact = (_ctx$compact = ctx.compact) !== null && _ctx$compact !== void 0 ? _ctx$compact : false;
        const hasAnchor = node.anchor !== void 0;
        if (cannotBeCompact(state, node, level)) compact = false;
        let body;
        let shouldPrintTag = node.tagged;
        const useBlockCollection = block && (node.kind === "mapping" || node.kind === "sequence") && node.style === COLLECTION_STYLE.BLOCK && node.items.length !== 0;
        if (node.kind === "mapping") {
          if (useBlockCollection) body = writeBlockMapping(state, level, node, compact);
          else body = writeFlowMapping(state, level, node);
        } else if (node.kind === "sequence") {
          if (useBlockCollection) {
            if (state.seqNoIndent && !isblockseq && level > 0) body = writeBlockSequence(state, level - 1, node, compact);
            else body = writeBlockSequence(state, level, node, compact);
          } else body = writeFlowSequence(state, level, node);
        } else {
          const layout = scalarLayout(state, node, parent, level, iskey, !block);
          detectAllowedStyles(layout);
          for (const rule of state.scalarStyleRules) rule(layout);
          body = renderScalar(layout);
          state.openEnded = (layout.style === SCALAR_STYLE.LITERAL_BLOCK || layout.style === SCALAR_STYLE.FOLDED_BLOCK) && (node.value === "\n" || node.value.endsWith("\n\n"));
          shouldPrintTag = node.tagged || body === "" && layout.flowOnly && (parent === null || parent === void 0 ? void 0 : parent.kind) === "sequence" && !hasAnchor || layout.style !== SCALAR_STYLE.PLAIN && node.tag !== state.defaultScalarTagName;
        }
        if ((node.kind === "mapping" || node.kind === "sequence") && !useBlockCollection) state.openEnded = false;
        if (useBlockCollection && compact && level > 0 && state.indent > 2) body = `${" ".repeat(state.indent - 2)}${body}`;
        const noBody = body === "";
        let text = body;
        if (shouldPrintTag || hasAnchor) {
          const props = [];
          const tag = shouldPrintTag ? nodeTagShort(node) : null;
          const anchor = hasAnchor ? `&${node.anchor}` : null;
          if (state.tagBeforeAnchor) {
            if (tag !== null) props.push(tag);
            if (anchor !== null) props.push(anchor);
          } else {
            if (anchor !== null) props.push(anchor);
            if (tag !== null) props.push(tag);
          }
          const sep = body === "" || body.charCodeAt(0) === CHAR_LINE_FEED ? "" : " ";
          text = `${props.join(" ")}${sep}${body}`;
        }
        return {
          text,
          noBody
        };
      }
      function rootStartsOwnLine(node) {
        return (node.kind === "sequence" || node.kind === "mapping") && node.style === COLLECTION_STYLE.BLOCK && node.items.length !== 0 && !node.tagged && node.anchor === void 0;
      }
      function writeDocumentDirectives(doc) {
        let result = "";
        for (const directive of doc.directives) {
          if (directive.kind === "yaml") {
            result += `%YAML ${directive.version}
`;
            continue;
          }
          const { handle, prefix } = directive;
          result += `%TAG ${handle} ${prefix}
`;
        }
        return result;
      }
      function present(documents, options) {
        const state = createPresenterState(options);
        let result = "";
        let previousEnded = false;
        for (let index = 0; index < documents.length; index += 1) {
          const doc = documents[index];
          state.openEnded = false;
          const directives = writeDocumentDirectives(doc);
          const hasDirectives = directives !== "";
          const marker = doc.explicitStart || hasDirectives || index > 0 && !previousEnded;
          result += directives;
          if (doc.contents === null) {
            if (marker) result += "---\n";
          } else if (marker) {
            const body = writeNode(state, 0, doc.contents, null, {
              block: true,
              compact: true
            }).text;
            const sep = body === "" ? "" : hasDirectives || rootStartsOwnLine(doc.contents) ? "\n" : " ";
            result += `---${sep}${body}
`;
          } else result += writeNode(state, 0, doc.contents, null, {
            block: true,
            compact: true
          }).text + "\n";
          previousEnded = doc.explicitEnd || state.openEnded;
          if (previousEnded) result += "...\n";
        }
        return result;
      }
      var DEFAULT_DUMP_OPTIONS = _objectSpread2(_objectSpread2({}, DEFAULT_PRESENTER_OPTIONS), {}, {
        schema: DUMP_SCHEMA,
        skipInvalid: false,
        noRefs: false,
        flowLevel: -1,
        sortKeys: false,
        transform: () => {
        }
      });
      function defaultCompareFn(a, b) {
        const x = String(a);
        const y = String(b);
        if (x < y) return -1;
        if (x > y) return 1;
        return 0;
      }
      function sortMappingKeys(documents, compareFn) {
        for (const doc of documents) {
          let placeAnchors2 = function(node) {
            if (node.anchor !== void 0) {
              const target = anchors.get(node.anchor);
              if (!target) return {
                kind: "alias",
                anchor: node.anchor
              };
              anchors.delete(node.anchor);
              node = target;
            }
            if (node.kind === "sequence") for (let i = 0; i < node.items.length; i++) node.items[i] = placeAnchors2(node.items[i]);
            else if (node.kind === "mapping") for (const item of node.items) {
              item.key = placeAnchors2(item.key);
              item.value = placeAnchors2(item.value);
            }
            return node;
          };
          var placeAnchors = placeAnchors2;
          const anchors = /* @__PURE__ */ new Map();
          visit([doc], (node) => {
            if (node.kind !== "alias" && node.anchor !== void 0) anchors.set(node.anchor, node);
            if (node.kind !== "mapping") return;
            node.items.sort((a, b) => compareFn(a.key.kind === "scalar" ? a.key.value : "", b.key.kind === "scalar" ? b.key.value : ""));
          });
          if (anchors.size === 0) continue;
          if (doc.contents) doc.contents = placeAnchors2(doc.contents);
        }
      }
      function dump(input, options = {}) {
        const opts = _objectSpread2(_objectSpread2({}, DEFAULT_DUMP_OPTIONS), options);
        const documents = jsToAst(input, opts.schema, {
          noRefs: opts.noRefs,
          skipInvalid: opts.skipInvalid
        });
        if (opts.sortKeys) sortMappingKeys(documents, opts.sortKeys === true ? defaultCompareFn : opts.sortKeys);
        if (opts.flowLevel >= 0) visit(documents, (node, ctx) => {
          if (ctx.depth < opts.flowLevel) return;
          if (node.kind === "sequence" || node.kind === "mapping") node.style = COLLECTION_STYLE.FLOW;
          return VISIT_SKIP;
        });
        opts.transform(documents);
        return present(documents, _objectSpread2(_objectSpread2({}, pick(opts, Object.keys(DEFAULT_PRESENTER_OPTIONS))), {}, { schema: opts.schema }));
      }
      var NO_RANGE = -1;
      function eventPosition(event) {
        if ("tagStart" in event && event.tagStart !== NO_RANGE) return event.tagStart;
        if ("anchorStart" in event && event.anchorStart !== NO_RANGE) return event.anchorStart;
        if ("valueStart" in event && event.valueStart !== NO_RANGE) return event.valueStart;
        if ("start" in event) return event.start;
        return 0;
      }
      function rawTag(state, event) {
        return event.tagStart === NO_RANGE ? "" : state.source.slice(event.tagStart, event.tagEnd);
      }
      function anchorName(state, event) {
        return event.anchorStart === NO_RANGE ? void 0 : state.source.slice(event.anchorStart, event.anchorEnd);
      }
      function buildScalar(state, event) {
        const value = getScalarValue(state.source, event);
        const raw = rawTag(state, event);
        let tag;
        let tagged = false;
        if (raw !== "") {
          tagged = true;
          tag = raw;
        } else if (event.style === SCALAR_STYLE.PLAIN) tag = state.schema.resolveImplicitScalarTag(value).tag.tagName;
        else tag = state.schema.defaultScalarTag.tagName;
        return {
          kind: "scalar",
          tag,
          tagged,
          style: event.style,
          anchor: anchorName(state, event),
          value
        };
      }
      function buildCollection(state, event, defaultTagName) {
        const raw = rawTag(state, event);
        let tag;
        let tagged = false;
        if (raw === "") tag = defaultTagName;
        else {
          tag = raw;
          tagged = true;
        }
        return {
          tag,
          tagged,
          style: event.style,
          anchor: anchorName(state, event)
        };
      }
      function addNode(state, node) {
        const frame = state.frames[state.frames.length - 1];
        if (frame.kind === "document") frame.doc.contents = node;
        else if (frame.kind === "sequence") frame.node.items.push(node);
        else if (frame.key) {
          frame.node.items.push({
            key: frame.key,
            value: node
          });
          frame.key = null;
        } else frame.key = node;
      }
      function eventsToAst(events, options) {
        const state = {
          source: options.source,
          schema: options.schema,
          eventIndex: 0,
          position: 0,
          frames: [],
          documents: []
        };
        while (state.eventIndex < events.length) {
          const event = events[state.eventIndex++];
          state.position = eventPosition(event);
          switch (event.type) {
            case EVENT_ID.DOCUMENT: {
              const doc = {
                contents: null,
                explicitStart: event.explicitStart,
                explicitEnd: event.explicitEnd,
                directives: event.directives
              };
              state.frames.push({
                kind: "document",
                doc
              });
              break;
            }
            case EVENT_ID.SCALAR:
              addNode(state, buildScalar(state, event));
              break;
            case EVENT_ID.SEQUENCE: {
              const { tag, tagged, style, anchor } = buildCollection(state, event, "tag:yaml.org,2002:seq");
              const node = {
                kind: "sequence",
                tag,
                tagged,
                style,
                anchor,
                items: []
              };
              state.frames.push({
                kind: "sequence",
                node
              });
              break;
            }
            case EVENT_ID.MAPPING: {
              const { tag, tagged, style, anchor } = buildCollection(state, event, "tag:yaml.org,2002:map");
              const node = {
                kind: "mapping",
                tag,
                tagged,
                style,
                anchor,
                items: []
              };
              state.frames.push({
                kind: "mapping",
                node,
                key: null
              });
              break;
            }
            case EVENT_ID.ALIAS:
              addNode(state, {
                kind: "alias",
                anchor: state.source.slice(event.anchorStart, event.anchorEnd)
              });
              break;
            case EVENT_ID.POP: {
              const frame = state.frames.pop();
              if (frame.kind === "mapping" && frame.key) throw new Error("incomplete mapping pair in event stream");
              if (frame.kind === "document") state.documents.push(frame.doc);
              else addNode(state, frame.node);
              break;
            }
          }
        }
        return state.documents;
      }
      var EVENT_DOCUMENT = EVENT_ID.DOCUMENT;
      var EVENT_SEQUENCE = EVENT_ID.SEQUENCE;
      var EVENT_MAPPING = EVENT_ID.MAPPING;
      var EVENT_SCALAR = EVENT_ID.SCALAR;
      var EVENT_ALIAS = EVENT_ID.ALIAS;
      var EVENT_POP = EVENT_ID.POP;
      var SCALAR_STYLE_PLAIN = SCALAR_STYLE.PLAIN;
      var SCALAR_STYLE_SINGLE_QUOTED = SCALAR_STYLE.SINGLE_QUOTED;
      var SCALAR_STYLE_DOUBLE_QUOTED = SCALAR_STYLE.DOUBLE_QUOTED;
      var SCALAR_STYLE_LITERAL_BLOCK = SCALAR_STYLE.LITERAL_BLOCK;
      var SCALAR_STYLE_FOLDED_BLOCK = SCALAR_STYLE.FOLDED_BLOCK;
      var COLLECTION_STYLE_BLOCK = COLLECTION_STYLE.BLOCK;
      var COLLECTION_STYLE_FLOW = COLLECTION_STYLE.FLOW;
      var CHOMPING_CLIP = CHOMPING_MODE.CLIP;
      var CHOMPING_STRIP = CHOMPING_MODE.STRIP;
      var CHOMPING_KEEP = CHOMPING_MODE.KEEP;
      exports.CHOMPING_CLIP = CHOMPING_CLIP;
      exports.CHOMPING_KEEP = CHOMPING_KEEP;
      exports.CHOMPING_MODE = CHOMPING_MODE;
      exports.CHOMPING_STRIP = CHOMPING_STRIP;
      exports.COLLECTION_STYLE = COLLECTION_STYLE;
      exports.COLLECTION_STYLE_BLOCK = COLLECTION_STYLE_BLOCK;
      exports.COLLECTION_STYLE_FLOW = COLLECTION_STYLE_FLOW;
      exports.CORE_SCHEMA = CORE_SCHEMA;
      exports.DEFAULT_SCALAR_STYLE_RULES = DEFAULT_SCALAR_STYLE_RULES;
      exports.DUMP_SCHEMA = DUMP_SCHEMA;
      exports.EVENT_ALIAS = EVENT_ALIAS;
      exports.EVENT_DOCUMENT = EVENT_DOCUMENT;
      exports.EVENT_ID = EVENT_ID;
      exports.EVENT_MAPPING = EVENT_MAPPING;
      exports.EVENT_POP = EVENT_POP;
      exports.EVENT_SCALAR = EVENT_SCALAR;
      exports.EVENT_SEQUENCE = EVENT_SEQUENCE;
      exports.FAILSAFE_SCHEMA = FAILSAFE_SCHEMA;
      exports.JSON_SCHEMA = JSON_SCHEMA;
      exports.NOT_RESOLVED = NOT_RESOLVED;
      exports.SCALAR_STYLE = SCALAR_STYLE;
      exports.SCALAR_STYLE_DOUBLE_QUOTED = SCALAR_STYLE_DOUBLE_QUOTED;
      exports.SCALAR_STYLE_FOLDED_BLOCK = SCALAR_STYLE_FOLDED_BLOCK;
      exports.SCALAR_STYLE_LITERAL_BLOCK = SCALAR_STYLE_LITERAL_BLOCK;
      exports.SCALAR_STYLE_PLAIN = SCALAR_STYLE_PLAIN;
      exports.SCALAR_STYLE_SINGLE_QUOTED = SCALAR_STYLE_SINGLE_QUOTED;
      exports.Schema = Schema;
      exports.VISIT_BREAK = VISIT_BREAK;
      exports.VISIT_SKIP = VISIT_SKIP;
      exports.YAML11_SCHEMA = YAML11_SCHEMA;
      exports.YAMLException = YAMLException;
      exports.binaryTag = binaryTag;
      exports.boolCoreTag = boolCoreTag;
      exports.boolJsonTag = boolJsonTag;
      exports.boolYaml11Tag = boolYaml11Tag;
      exports.constructFromEvents = constructFromEvents;
      exports.defineMappingTag = defineMappingTag;
      exports.defineScalarTag = defineScalarTag;
      exports.defineSequenceTag = defineSequenceTag;
      exports.dump = dump;
      exports.eventsToAst = eventsToAst;
      exports.floatCoreTag = floatCoreTag;
      exports.floatJsonTag = floatJsonTag;
      exports.floatYaml11Tag = floatYaml11Tag;
      exports.getScalarValue = getScalarValue;
      exports.intCoreTag = intCoreTag;
      exports.intJsonTag = intJsonTag;
      exports.intYaml11Tag = intYaml11Tag;
      exports.jsToAst = jsToAst;
      exports.legacyMapTag = legacyMapTag;
      exports.load = load;
      exports.loadAll = loadAll;
      exports.mapTag = mapTag;
      exports.mergeTag = mergeTag;
      exports.nullCoreTag = nullCoreTag;
      exports.nullJsonTag = nullJsonTag;
      exports.nullYaml11Tag = nullYaml11Tag;
      exports.omapTag = omapTag;
      exports.pairsTag = pairsTag;
      exports.parseEvents = parseEvents;
      exports.present = present;
      exports.realMapTag = realMapTag;
      exports.seqTag = seqTag;
      exports.setTag = setTag;
      exports.strTag = strTag;
      exports.timestampTag = timestampTag;
      exports.visit = visit;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/directives/directives.js
  var require_directives = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/directives/directives.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.locals = exports.globals = exports.default = void 0;
      var globals = exports.globals = Object.assign(/* @__PURE__ */ Object.create(null), {
        headingDivider: (value) => {
          const headings = [1, 2, 3, 4, 5, 6];
          const toInt = (v) => Array.isArray(v) || Number.isNaN(v) ? v : Number.parseInt(v, 10);
          const converted = toInt(value);
          if (Array.isArray(converted)) {
            const convertedArr = converted.map(toInt);
            return {
              headingDivider: headings.filter((v) => convertedArr.includes(v))
            };
          }
          if (value === "false") return {
            headingDivider: false
          };
          if (headings.includes(converted)) return {
            headingDivider: converted
          };
          return {};
        },
        style: (v) => ({
          style: v
        }),
        theme: (v, marpit) => marpit.themeSet.has(v) ? {
          theme: v
        } : {},
        lang: (v) => ({
          lang: v
        })
      });
      var locals = exports.locals = Object.assign(/* @__PURE__ */ Object.create(null), {
        backgroundColor: (v) => ({
          backgroundColor: v
        }),
        backgroundImage: (v) => ({
          backgroundImage: v
        }),
        backgroundPosition: (v) => ({
          backgroundPosition: v
        }),
        backgroundRepeat: (v) => ({
          backgroundRepeat: v
        }),
        backgroundSize: (v) => ({
          backgroundSize: v
        }),
        class: (v) => ({
          class: Array.isArray(v) ? v.join(" ") : v
        }),
        color: (v) => ({
          color: v
        }),
        footer: (v) => typeof v === "string" ? {
          footer: v
        } : {},
        header: (v) => typeof v === "string" ? {
          header: v
        } : {},
        paginate: (v) => {
          const normalized = (v || "").toLowerCase();
          if (["hold", "skip"].includes(normalized)) return {
            paginate: normalized
          };
          return {
            paginate: normalized === "true"
          };
        }
      });
      var _default = exports.default = [...Object.keys(globals), ...Object.keys(locals)];
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/directives/yaml.js
  var require_yaml = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/directives/yaml.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.yaml = exports.default = void 0;
      var _jsYaml = require_js_yaml_cjs();
      var _directives = _interopRequireDefault(require_directives());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var createPatterns = (keys) => {
        const set = /* @__PURE__ */ new Set();
        for (const k of keys) {
          const normalized = "_?" + k.replace(/[.*+?^=!:${}()|[\]\\/]/g, "\\$&");
          set.add(normalized);
          set.add(`"${normalized}"`);
          set.add(`'${normalized}'`);
        }
        return [...set.values()];
      };
      var yamlSpecialChars = `["'{|>~&*`;
      function parse(text) {
        try {
          const obj = (0, _jsYaml.load)(text, {
            schema: _jsYaml.FAILSAFE_SCHEMA
          });
          if (obj === null || typeof obj !== "object") return false;
          return obj;
        } catch {
          return false;
        }
      }
      function convertLoose(text, looseDirectives) {
        const keyPattern = `(?:${createPatterns(looseDirectives).join("|")})`;
        const looseMatcher = new RegExp(`^(${keyPattern}\\s*:)(.+)$`);
        let normalized = "";
        for (const line of text.split(/\r?\n/)) normalized += `${line.replace(looseMatcher, (original, prop, value) => {
          const trimmed = value.trim();
          if (trimmed.length === 0 || yamlSpecialChars.includes(trimmed[0])) return original;
          const spaceLength = value.length - value.trimLeft().length;
          const spaces = value.substring(0, spaceLength);
          return `${prop}${spaces}"${trimmed.split('"').join('\\"')}"`;
        })}
`;
        return normalized.trim();
      }
      var yaml = (text, looseDirectives = false) => parse(looseDirectives ? convertLoose(text, [..._directives.default, ...Array.isArray(looseDirectives) ? looseDirectives : []]) : text);
      exports.yaml = yaml;
      var _default = exports.default = yaml;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/comment.js
  var require_comment2 = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/comment.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.comment = void 0;
      exports.markAsParsed = markAsParsed;
      var _plugin = _interopRequireDefault(require_plugin());
      var _yaml = require_yaml();
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var commentMatcher = /<!--+\s*([\s\S]*?)\s*--+>/;
      var commentMatcherOpening = /^<!--/;
      var commentMatcherClosing = /-->/;
      var magicCommentMatchers = [
        // Prettier
        /^prettier-ignore(-(start|end))?$/,
        // markdownlint
        /^markdownlint-((disable|enable).*|capture|restore)$/,
        // remark-lint (remark-message-control)
        /^lint (disable|enable|ignore).*$/
      ];
      function markAsParsed(token, kind) {
        token.meta = token.meta || {};
        token.meta.marpitCommentParsed = kind;
      }
      function _comment(md) {
        const parse = (token, content) => {
          const parsed = (0, _yaml.yaml)(content, !!md.marpit.options.looseYAML);
          token.meta = token.meta || {};
          token.meta.marpitParsedDirectives = parsed === false ? {} : parsed;
          for (const magicCommentMatcher of magicCommentMatchers) {
            if (magicCommentMatcher.test(content.trim())) {
              markAsParsed(token, "well-known-magic-comment");
              break;
            }
          }
        };
        md.block.ruler.before("html_block", "marpit_comment", (state, startLine, endLine, silent) => {
          let pos = state.bMarks[startLine] + state.tShift[startLine];
          if (state.src.charCodeAt(pos) !== 60) return false;
          let max = state.eMarks[startLine];
          let line = state.src.slice(pos, max);
          if (!commentMatcherOpening.test(line)) return false;
          if (silent) return true;
          let nextLine = startLine + 1;
          if (!commentMatcherClosing.test(line)) {
            while (nextLine < endLine) {
              if (state.sCount[nextLine] < state.blkIndent) break;
              pos = state.bMarks[nextLine] + state.tShift[nextLine];
              max = state.eMarks[nextLine];
              line = state.src.slice(pos, max);
              nextLine += 1;
              if (commentMatcherClosing.test(line)) break;
            }
          }
          state.line = nextLine;
          const token = state.push("marpit_comment", "", 0);
          token.map = [startLine, nextLine];
          token.markup = state.getLines(startLine, nextLine, state.blkIndent, true);
          token.hidden = true;
          const matchedContent = commentMatcher.exec(token.markup);
          token.content = matchedContent ? matchedContent[1].trim() : "";
          parse(token, token.content);
          return true;
        });
        md.inline.ruler.before("html_inline", "marpit_inline_comment", (state, silent) => {
          const {
            posMax,
            src
          } = state;
          if (state.pos + 2 >= posMax || src.charCodeAt(state.pos) !== 60 || src.charCodeAt(state.pos + 1) !== 33) return false;
          const match = src.slice(state.pos).match(commentMatcher);
          if (!match) return false;
          if (!silent) {
            const token = state.push("marpit_comment", "", 0);
            token.hidden = true;
            token.markup = src.slice(state.pos, state.pos + match[0].length);
            token.content = match[1].trim();
            parse(token, token.content);
          }
          state.pos += match[0].length;
          return true;
        });
      }
      var comment = exports.comment = (0, _plugin.default)(_comment);
      var _default = exports.default = comment;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/container.js
  var require_container2 = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/container.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.container = void 0;
      var _wrap_array = require_wrap_array();
      var _wrap_tokens = require_wrap_tokens();
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _container(md) {
        const containers = (0, _wrap_array.wrapArray)(md.marpit.options.container);
        if (!containers) return;
        const target = [...containers].reverse();
        md.core.ruler.push("marpit_containers", (state) => {
          if (state.inlineMode) return;
          for (const cont of target) state.tokens = (0, _wrap_tokens.wrapTokens)(state.Token, "marpit_containers", cont, state.tokens);
        });
      }
      var container = exports.container = (0, _plugin.default)(_container);
      var _default = exports.default = container;
    }
  });

  // node_modules/lodash.kebabcase/index.js
  var require_lodash = __commonJS({
    "node_modules/lodash.kebabcase/index.js"(exports, module) {
      var INFINITY = 1 / 0;
      var symbolTag = "[object Symbol]";
      var reAsciiWord = /[^\x00-\x2f\x3a-\x40\x5b-\x60\x7b-\x7f]+/g;
      var reLatin = /[\xc0-\xd6\xd8-\xf6\xf8-\xff\u0100-\u017f]/g;
      var rsAstralRange = "\\ud800-\\udfff";
      var rsComboMarksRange = "\\u0300-\\u036f\\ufe20-\\ufe23";
      var rsComboSymbolsRange = "\\u20d0-\\u20f0";
      var rsDingbatRange = "\\u2700-\\u27bf";
      var rsLowerRange = "a-z\\xdf-\\xf6\\xf8-\\xff";
      var rsMathOpRange = "\\xac\\xb1\\xd7\\xf7";
      var rsNonCharRange = "\\x00-\\x2f\\x3a-\\x40\\x5b-\\x60\\x7b-\\xbf";
      var rsPunctuationRange = "\\u2000-\\u206f";
      var rsSpaceRange = " \\t\\x0b\\f\\xa0\\ufeff\\n\\r\\u2028\\u2029\\u1680\\u180e\\u2000\\u2001\\u2002\\u2003\\u2004\\u2005\\u2006\\u2007\\u2008\\u2009\\u200a\\u202f\\u205f\\u3000";
      var rsUpperRange = "A-Z\\xc0-\\xd6\\xd8-\\xde";
      var rsVarRange = "\\ufe0e\\ufe0f";
      var rsBreakRange = rsMathOpRange + rsNonCharRange + rsPunctuationRange + rsSpaceRange;
      var rsApos = "['\u2019]";
      var rsBreak = "[" + rsBreakRange + "]";
      var rsCombo = "[" + rsComboMarksRange + rsComboSymbolsRange + "]";
      var rsDigits = "\\d+";
      var rsDingbat = "[" + rsDingbatRange + "]";
      var rsLower = "[" + rsLowerRange + "]";
      var rsMisc = "[^" + rsAstralRange + rsBreakRange + rsDigits + rsDingbatRange + rsLowerRange + rsUpperRange + "]";
      var rsFitz = "\\ud83c[\\udffb-\\udfff]";
      var rsModifier = "(?:" + rsCombo + "|" + rsFitz + ")";
      var rsNonAstral = "[^" + rsAstralRange + "]";
      var rsRegional = "(?:\\ud83c[\\udde6-\\uddff]){2}";
      var rsSurrPair = "[\\ud800-\\udbff][\\udc00-\\udfff]";
      var rsUpper = "[" + rsUpperRange + "]";
      var rsZWJ = "\\u200d";
      var rsLowerMisc = "(?:" + rsLower + "|" + rsMisc + ")";
      var rsUpperMisc = "(?:" + rsUpper + "|" + rsMisc + ")";
      var rsOptLowerContr = "(?:" + rsApos + "(?:d|ll|m|re|s|t|ve))?";
      var rsOptUpperContr = "(?:" + rsApos + "(?:D|LL|M|RE|S|T|VE))?";
      var reOptMod = rsModifier + "?";
      var rsOptVar = "[" + rsVarRange + "]?";
      var rsOptJoin = "(?:" + rsZWJ + "(?:" + [rsNonAstral, rsRegional, rsSurrPair].join("|") + ")" + rsOptVar + reOptMod + ")*";
      var rsSeq = rsOptVar + reOptMod + rsOptJoin;
      var rsEmoji = "(?:" + [rsDingbat, rsRegional, rsSurrPair].join("|") + ")" + rsSeq;
      var reApos = RegExp(rsApos, "g");
      var reComboMark = RegExp(rsCombo, "g");
      var reUnicodeWord = RegExp([
        rsUpper + "?" + rsLower + "+" + rsOptLowerContr + "(?=" + [rsBreak, rsUpper, "$"].join("|") + ")",
        rsUpperMisc + "+" + rsOptUpperContr + "(?=" + [rsBreak, rsUpper + rsLowerMisc, "$"].join("|") + ")",
        rsUpper + "?" + rsLowerMisc + "+" + rsOptLowerContr,
        rsUpper + "+" + rsOptUpperContr,
        rsDigits,
        rsEmoji
      ].join("|"), "g");
      var reHasUnicodeWord = /[a-z][A-Z]|[A-Z]{2,}[a-z]|[0-9][a-zA-Z]|[a-zA-Z][0-9]|[^a-zA-Z0-9 ]/;
      var deburredLetters = {
        // Latin-1 Supplement block.
        "\xC0": "A",
        "\xC1": "A",
        "\xC2": "A",
        "\xC3": "A",
        "\xC4": "A",
        "\xC5": "A",
        "\xE0": "a",
        "\xE1": "a",
        "\xE2": "a",
        "\xE3": "a",
        "\xE4": "a",
        "\xE5": "a",
        "\xC7": "C",
        "\xE7": "c",
        "\xD0": "D",
        "\xF0": "d",
        "\xC8": "E",
        "\xC9": "E",
        "\xCA": "E",
        "\xCB": "E",
        "\xE8": "e",
        "\xE9": "e",
        "\xEA": "e",
        "\xEB": "e",
        "\xCC": "I",
        "\xCD": "I",
        "\xCE": "I",
        "\xCF": "I",
        "\xEC": "i",
        "\xED": "i",
        "\xEE": "i",
        "\xEF": "i",
        "\xD1": "N",
        "\xF1": "n",
        "\xD2": "O",
        "\xD3": "O",
        "\xD4": "O",
        "\xD5": "O",
        "\xD6": "O",
        "\xD8": "O",
        "\xF2": "o",
        "\xF3": "o",
        "\xF4": "o",
        "\xF5": "o",
        "\xF6": "o",
        "\xF8": "o",
        "\xD9": "U",
        "\xDA": "U",
        "\xDB": "U",
        "\xDC": "U",
        "\xF9": "u",
        "\xFA": "u",
        "\xFB": "u",
        "\xFC": "u",
        "\xDD": "Y",
        "\xFD": "y",
        "\xFF": "y",
        "\xC6": "Ae",
        "\xE6": "ae",
        "\xDE": "Th",
        "\xFE": "th",
        "\xDF": "ss",
        // Latin Extended-A block.
        "\u0100": "A",
        "\u0102": "A",
        "\u0104": "A",
        "\u0101": "a",
        "\u0103": "a",
        "\u0105": "a",
        "\u0106": "C",
        "\u0108": "C",
        "\u010A": "C",
        "\u010C": "C",
        "\u0107": "c",
        "\u0109": "c",
        "\u010B": "c",
        "\u010D": "c",
        "\u010E": "D",
        "\u0110": "D",
        "\u010F": "d",
        "\u0111": "d",
        "\u0112": "E",
        "\u0114": "E",
        "\u0116": "E",
        "\u0118": "E",
        "\u011A": "E",
        "\u0113": "e",
        "\u0115": "e",
        "\u0117": "e",
        "\u0119": "e",
        "\u011B": "e",
        "\u011C": "G",
        "\u011E": "G",
        "\u0120": "G",
        "\u0122": "G",
        "\u011D": "g",
        "\u011F": "g",
        "\u0121": "g",
        "\u0123": "g",
        "\u0124": "H",
        "\u0126": "H",
        "\u0125": "h",
        "\u0127": "h",
        "\u0128": "I",
        "\u012A": "I",
        "\u012C": "I",
        "\u012E": "I",
        "\u0130": "I",
        "\u0129": "i",
        "\u012B": "i",
        "\u012D": "i",
        "\u012F": "i",
        "\u0131": "i",
        "\u0134": "J",
        "\u0135": "j",
        "\u0136": "K",
        "\u0137": "k",
        "\u0138": "k",
        "\u0139": "L",
        "\u013B": "L",
        "\u013D": "L",
        "\u013F": "L",
        "\u0141": "L",
        "\u013A": "l",
        "\u013C": "l",
        "\u013E": "l",
        "\u0140": "l",
        "\u0142": "l",
        "\u0143": "N",
        "\u0145": "N",
        "\u0147": "N",
        "\u014A": "N",
        "\u0144": "n",
        "\u0146": "n",
        "\u0148": "n",
        "\u014B": "n",
        "\u014C": "O",
        "\u014E": "O",
        "\u0150": "O",
        "\u014D": "o",
        "\u014F": "o",
        "\u0151": "o",
        "\u0154": "R",
        "\u0156": "R",
        "\u0158": "R",
        "\u0155": "r",
        "\u0157": "r",
        "\u0159": "r",
        "\u015A": "S",
        "\u015C": "S",
        "\u015E": "S",
        "\u0160": "S",
        "\u015B": "s",
        "\u015D": "s",
        "\u015F": "s",
        "\u0161": "s",
        "\u0162": "T",
        "\u0164": "T",
        "\u0166": "T",
        "\u0163": "t",
        "\u0165": "t",
        "\u0167": "t",
        "\u0168": "U",
        "\u016A": "U",
        "\u016C": "U",
        "\u016E": "U",
        "\u0170": "U",
        "\u0172": "U",
        "\u0169": "u",
        "\u016B": "u",
        "\u016D": "u",
        "\u016F": "u",
        "\u0171": "u",
        "\u0173": "u",
        "\u0174": "W",
        "\u0175": "w",
        "\u0176": "Y",
        "\u0177": "y",
        "\u0178": "Y",
        "\u0179": "Z",
        "\u017B": "Z",
        "\u017D": "Z",
        "\u017A": "z",
        "\u017C": "z",
        "\u017E": "z",
        "\u0132": "IJ",
        "\u0133": "ij",
        "\u0152": "Oe",
        "\u0153": "oe",
        "\u0149": "'n",
        "\u017F": "ss"
      };
      var freeGlobal = typeof global == "object" && global && global.Object === Object && global;
      var freeSelf = typeof self == "object" && self && self.Object === Object && self;
      var root = freeGlobal || freeSelf || Function("return this")();
      function arrayReduce(array, iteratee, accumulator, initAccum) {
        var index = -1, length = array ? array.length : 0;
        if (initAccum && length) {
          accumulator = array[++index];
        }
        while (++index < length) {
          accumulator = iteratee(accumulator, array[index], index, array);
        }
        return accumulator;
      }
      function asciiWords(string) {
        return string.match(reAsciiWord) || [];
      }
      function basePropertyOf(object) {
        return function(key) {
          return object == null ? void 0 : object[key];
        };
      }
      var deburrLetter = basePropertyOf(deburredLetters);
      function hasUnicodeWord(string) {
        return reHasUnicodeWord.test(string);
      }
      function unicodeWords(string) {
        return string.match(reUnicodeWord) || [];
      }
      var objectProto = Object.prototype;
      var objectToString = objectProto.toString;
      var Symbol2 = root.Symbol;
      var symbolProto = Symbol2 ? Symbol2.prototype : void 0;
      var symbolToString = symbolProto ? symbolProto.toString : void 0;
      function baseToString(value) {
        if (typeof value == "string") {
          return value;
        }
        if (isSymbol(value)) {
          return symbolToString ? symbolToString.call(value) : "";
        }
        var result = value + "";
        return result == "0" && 1 / value == -INFINITY ? "-0" : result;
      }
      function createCompounder(callback) {
        return function(string) {
          return arrayReduce(words(deburr(string).replace(reApos, "")), callback, "");
        };
      }
      function isObjectLike(value) {
        return !!value && typeof value == "object";
      }
      function isSymbol(value) {
        return typeof value == "symbol" || isObjectLike(value) && objectToString.call(value) == symbolTag;
      }
      function toString(value) {
        return value == null ? "" : baseToString(value);
      }
      function deburr(string) {
        string = toString(string);
        return string && string.replace(reLatin, deburrLetter).replace(reComboMark, "");
      }
      var kebabCase = createCompounder(function(result, word, index) {
        return result + (index ? "-" : "") + word.toLowerCase();
      });
      function words(string, pattern, guard) {
        string = toString(string);
        pattern = guard ? void 0 : pattern;
        if (pattern === void 0) {
          return hasUnicodeWord(string) ? unicodeWords(string) : asciiWords(string);
        }
        return string.match(pattern) || [];
      }
      module.exports = kebabCase;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/directives/apply.js
  var require_apply2 = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/directives/apply.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.apply = void 0;
      var _lodash = _interopRequireDefault(require_lodash());
      var _inline_style = _interopRequireDefault(require_inline_style());
      var _plugin = _interopRequireDefault(require_plugin());
      var _directives = _interopRequireDefault(require_directives());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _apply(md, opts = {}) {
        const {
          marpit
        } = md;
        const {
          lang
        } = marpit.options;
        const dataset = opts.dataset === void 0 ? true : !!opts.dataset;
        const css = opts.css === void 0 ? true : !!opts.css;
        const {
          global: global2,
          local
        } = marpit.customDirectives;
        const directives = [...Object.keys(global2), ...Object.keys(local), ..._directives.default];
        md.core.ruler.after("marpit_directives_parse", "marpit_directives_apply", (state) => {
          if (state.inlineMode) return;
          let pageNumber = 0;
          const tokensForPaginationTotal = [];
          for (const token of state.tokens) {
            const {
              marpitDirectives
            } = token.meta || {};
            if (token.type === "marpit_slide_open") {
              if (!(marpitDirectives?.paginate === "skip" || marpitDirectives?.paginate === "hold")) {
                pageNumber += 1;
              }
            }
            if (marpitDirectives) {
              const style = new _inline_style.default(token.attrGet("style"));
              for (const dir of Object.keys(marpitDirectives)) {
                if (directives.includes(dir)) {
                  const value = marpitDirectives[dir];
                  if (value) {
                    const kebabCaseDir = (0, _lodash.default)(dir);
                    if (dataset) token.attrSet(`data-${kebabCaseDir}`, value);
                    if (css) style.set(`--${kebabCaseDir}`, value);
                  }
                }
              }
              if (marpitDirectives.lang || lang) token.attrSet("lang", marpitDirectives.lang || lang);
              if (marpitDirectives.class) token.attrJoin("class", marpitDirectives.class);
              if (marpitDirectives.color) style.set("color", marpitDirectives.color);
              if (marpitDirectives.backgroundColor) style.set("background-color", marpitDirectives.backgroundColor).set("background-image", "none");
              if (marpitDirectives.backgroundImage) {
                style.set("background-image", marpitDirectives.backgroundImage).set("background-position", "center").set("background-repeat", "no-repeat").set("background-size", "cover");
                if (marpitDirectives.backgroundPosition) style.set("background-position", marpitDirectives.backgroundPosition);
                if (marpitDirectives.backgroundRepeat) style.set("background-repeat", marpitDirectives.backgroundRepeat);
                if (marpitDirectives.backgroundSize) style.set("background-size", marpitDirectives.backgroundSize);
              }
              if (marpitDirectives.paginate && marpitDirectives.paginate !== "skip") {
                if (pageNumber <= 0) pageNumber = 1;
                token.attrSet("data-marpit-pagination", pageNumber);
                tokensForPaginationTotal.push(token);
              }
              if (marpitDirectives.header) token.meta.marpitHeader = marpitDirectives.header;
              if (marpitDirectives.footer) token.meta.marpitFooter = marpitDirectives.footer;
              const styleStr = style.toString();
              if (styleStr !== "") token.attrSet("style", styleStr);
            }
          }
          for (const token of tokensForPaginationTotal) {
            token.attrSet("data-marpit-pagination-total", pageNumber);
          }
        });
      }
      var apply = exports.apply = (0, _plugin.default)(_apply);
      var _default = exports.default = apply;
    }
  });

  // node_modules/markdown-it-front-matter/index.js
  var require_markdown_it_front_matter = __commonJS({
    "node_modules/markdown-it-front-matter/index.js"(exports, module) {
      "use strict";
      module.exports = function front_matter_plugin(md, cb) {
        var min_markers = 3, marker_str = "-", marker_char = marker_str.charCodeAt(0), marker_len = marker_str.length;
        function frontMatter(state, startLine, endLine, silent) {
          var pos, nextLine, marker_count, token, old_parent, old_line_max, start_content, auto_closed = false, start = state.bMarks[startLine] + state.tShift[startLine], max = state.eMarks[startLine];
          if (startLine !== 0 || marker_char !== state.src.charCodeAt(0)) {
            return false;
          }
          for (pos = start + 1; pos <= max; pos++) {
            if (marker_str[(pos - start) % marker_len] !== state.src[pos]) {
              start_content = pos + 1;
              break;
            }
          }
          marker_count = Math.floor((pos - start) / marker_len);
          if (marker_count < min_markers) {
            return false;
          }
          pos -= (pos - start) % marker_len;
          if (silent) {
            return true;
          }
          nextLine = startLine;
          for (; ; ) {
            nextLine++;
            if (nextLine >= endLine) {
              break;
            }
            if (state.src.slice(start, max) === "...") {
              break;
            }
            start = state.bMarks[nextLine] + state.tShift[nextLine];
            max = state.eMarks[nextLine];
            if (start < max && state.sCount[nextLine] < state.blkIndent) {
              break;
            }
            if (marker_char !== state.src.charCodeAt(start)) {
              continue;
            }
            if (state.sCount[nextLine] - state.blkIndent >= 4) {
              continue;
            }
            for (pos = start + 1; pos <= max; pos++) {
              if (marker_str[(pos - start) % marker_len] !== state.src[pos]) {
                break;
              }
            }
            if (Math.floor((pos - start) / marker_len) < marker_count) {
              continue;
            }
            pos -= (pos - start) % marker_len;
            pos = state.skipSpaces(pos);
            if (pos < max) {
              continue;
            }
            auto_closed = true;
            break;
          }
          old_parent = state.parentType;
          old_line_max = state.lineMax;
          state.parentType = "container";
          state.lineMax = nextLine;
          token = state.push("front_matter", null, 0);
          token.hidden = true;
          token.markup = state.src.slice(startLine, pos);
          token.block = true;
          token.map = [startLine, nextLine + (auto_closed ? 1 : 0)];
          token.meta = state.src.slice(start_content, start - 1);
          state.parentType = old_parent;
          state.lineMax = old_line_max;
          state.line = nextLine + (auto_closed ? 1 : 0);
          cb(token.meta);
          return true;
        }
        md.block.ruler.before(
          "table",
          "front_matter",
          frontMatter,
          {
            alt: [
              "paragraph",
              "reference",
              "blockquote",
              "list"
            ]
          }
        );
      };
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/directives/parse.js
  var require_parse3 = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/directives/parse.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.parse = exports.default = void 0;
      var _markdownItFrontMatter = _interopRequireDefault(require_markdown_it_front_matter());
      var _plugin = _interopRequireDefault(require_plugin());
      var _comment = require_comment2();
      var directives = _interopRequireWildcard(require_directives());
      var _yaml = require_yaml();
      function _interopRequireWildcard(e, t) {
        if ("function" == typeof WeakMap) var r = /* @__PURE__ */ new WeakMap(), n = /* @__PURE__ */ new WeakMap();
        return (_interopRequireWildcard = function(e2, t2) {
          if (!t2 && e2 && e2.__esModule) return e2;
          var o, i, f = { __proto__: null, default: e2 };
          if (null === e2 || "object" != typeof e2 && "function" != typeof e2) return f;
          if (o = t2 ? n : r) {
            if (o.has(e2)) return o.get(e2);
            o.set(e2, f);
          }
          for (const t3 in e2) "default" !== t3 && {}.hasOwnProperty.call(e2, t3) && ((i = (o = Object.defineProperty) && Object.getOwnPropertyDescriptor(e2, t3)) && (i.get || i.set) ? o(f, t3, i) : f[t3] = e2[t3]);
          return f;
        })(e, t);
      }
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var isDirectiveComment = (token) => token.type === "marpit_comment" && token.meta.marpitParsedDirectives;
      function _parse(md, opts = {}) {
        const {
          marpit
        } = md;
        const applyBuiltinDirectives = (newProps, builtinDirectives) => {
          let ret = {};
          for (const prop of Object.keys(newProps)) {
            if (builtinDirectives[prop]) {
              ret = {
                ...ret,
                ...builtinDirectives[prop](newProps[prop], marpit)
              };
            } else {
              ret[prop] = newProps[prop];
            }
          }
          return ret;
        };
        const frontMatter = opts.frontMatter === void 0 ? true : !!opts.frontMatter;
        let frontMatterObject = {};
        if (frontMatter) {
          md.core.ruler.before("block", "marpit_directives_front_matter", (state) => {
            frontMatterObject = {};
            if (!state.inlineMode) marpit.lastGlobalDirectives = {};
          });
          md.use(_markdownItFrontMatter.default, (fm) => {
            frontMatterObject.text = fm;
            const parsed = (0, _yaml.yaml)(fm, marpit.options.looseYAML ? [...Object.keys(marpit.customDirectives.global), ...Object.keys(marpit.customDirectives.local)] : false);
            if (parsed !== false) frontMatterObject.yaml = parsed;
          });
        }
        md.core.ruler.after("inline", "marpit_directives_global_parse", (state) => {
          if (state.inlineMode) return;
          let globalDirectives = {};
          const applyDirectives = (obj) => {
            let recognized = false;
            for (const key of Object.keys(obj)) {
              if (directives.globals[key]) {
                recognized = true;
                globalDirectives = {
                  ...globalDirectives,
                  ...directives.globals[key](obj[key], marpit)
                };
              } else if (marpit.customDirectives.global[key]) {
                recognized = true;
                globalDirectives = {
                  ...globalDirectives,
                  ...applyBuiltinDirectives(marpit.customDirectives.global[key](obj[key], marpit), directives.globals)
                };
              }
            }
            return recognized;
          };
          if (frontMatterObject.yaml) applyDirectives(frontMatterObject.yaml);
          for (const token of state.tokens) {
            if (isDirectiveComment(token) && applyDirectives(token.meta.marpitParsedDirectives)) {
              (0, _comment.markAsParsed)(token, "directive");
            } else if (token.type === "inline") {
              for (const t of token.children) {
                if (isDirectiveComment(t) && applyDirectives(t.meta.marpitParsedDirectives)) (0, _comment.markAsParsed)(t, "directive");
              }
            }
          }
          marpit.lastGlobalDirectives = {
            ...globalDirectives
          };
        });
        md.core.ruler.after("marpit_slide", "marpit_directives_parse", (state) => {
          if (state.inlineMode) return;
          const slides = [];
          const cursor = {
            slide: void 0,
            local: {},
            spot: {}
          };
          const applyDirectives = (obj) => {
            let recognized = false;
            for (const key of Object.keys(obj)) {
              if (directives.locals[key]) {
                recognized = true;
                cursor.local = {
                  ...cursor.local,
                  ...directives.locals[key](obj[key], marpit)
                };
              } else if (marpit.customDirectives.local[key]) {
                recognized = true;
                cursor.local = {
                  ...cursor.local,
                  ...applyBuiltinDirectives(marpit.customDirectives.local[key](obj[key], marpit), directives.locals)
                };
              }
              if (key.startsWith("_")) {
                const spotKey = key.slice(1);
                if (directives.locals[spotKey]) {
                  recognized = true;
                  cursor.spot = {
                    ...cursor.spot,
                    ...directives.locals[spotKey](obj[key], marpit)
                  };
                } else if (marpit.customDirectives.local[spotKey]) {
                  recognized = true;
                  cursor.spot = {
                    ...cursor.spot,
                    ...applyBuiltinDirectives(marpit.customDirectives.local[spotKey](obj[key], marpit), directives.locals)
                  };
                }
              }
            }
            return recognized;
          };
          if (frontMatterObject.yaml) applyDirectives(frontMatterObject.yaml);
          for (const token of state.tokens) {
            if (token.meta && token.meta.marpitSlideElement === 1) {
              token.meta.marpitDirectives = {};
              slides.push(token);
              cursor.slide = token;
            } else if (token.meta && token.meta.marpitSlideElement === -1) {
              cursor.slide.meta.marpitDirectives = {
                ...cursor.slide.meta.marpitDirectives,
                ...cursor.local,
                ...cursor.spot
              };
              cursor.spot = {};
            } else if (isDirectiveComment(token) && applyDirectives(token.meta.marpitParsedDirectives)) {
              (0, _comment.markAsParsed)(token, "directive");
            } else if (token.type === "inline") {
              for (const t of token.children) {
                if (isDirectiveComment(t) && applyDirectives(t.meta.marpitParsedDirectives)) (0, _comment.markAsParsed)(t, "directive");
              }
            }
          }
          for (const token of slides) token.meta.marpitDirectives = {
            ...token.meta.marpitDirectives,
            ...marpit.lastGlobalDirectives
          };
        });
      }
      var parse = exports.parse = (0, _plugin.default)(_parse);
      var _default = exports.default = parse;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/fragment.js
  var require_fragment = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/fragment.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.fragment = exports.default = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var fragmentedListMarkups = ["*", ")"];
      function _fragment(md) {
        md.core.ruler.after("marpit_directives_parse", "marpit_fragment", (state) => {
          if (state.inlineMode) return;
          for (const token of state.tokens) {
            if (token.type === "list_item_open" && fragmentedListMarkups.includes(token.markup)) {
              token.meta = token.meta || {};
              token.meta.marpitFragment = true;
            }
          }
        });
        md.core.ruler.after("marpit_fragment", "marpit_apply_fragment", (state) => {
          if (state.inlineMode) return;
          const fragments = {
            slide: void 0,
            count: 0
          };
          for (const token of state.tokens) {
            if (token.meta && token.meta.marpitSlideElement === 1) {
              fragments.slide = token;
              fragments.count = 0;
            } else if (token.meta && token.meta.marpitSlideElement === -1) {
              if (fragments.slide && fragments.count > 0) {
                fragments.slide.attrSet("data-marpit-fragments", fragments.count);
              }
            } else if (token.meta && token.meta.marpitFragment) {
              fragments.count += 1;
              token.meta.marpitFragment = fragments.count;
              token.attrSet("data-marpit-fragment", fragments.count);
            }
          }
        });
      }
      var fragment = exports.fragment = (0, _plugin.default)(_fragment);
      var _default = exports.default = fragment;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/header_and_footer.js
  var require_header_and_footer = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/header_and_footer.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.headerAndFooter = exports.default = void 0;
      var _wrap_tokens = require_wrap_tokens();
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _headerAndFooter(md) {
        md.core.ruler.after("marpit_directives_apply", "marpit_header_and_footer", (state) => {
          if (state.inlineMode) return;
          const parsedInlines = /* @__PURE__ */ new Map();
          const getParsed = (markdown) => {
            let parsed = parsedInlines.get(markdown);
            if (!parsed) {
              parsed = md.parseInline(markdown, state.env);
              delete parsed.map;
              parsedInlines.set(markdown, parsed);
            }
            return parsed;
          };
          const createMarginalTokens = (tag, markdown) => (0, _wrap_tokens.wrapTokens)(state.Token, `marpit_${tag}`, {
            tag,
            close: {
              block: true
            }
          }, getParsed(markdown));
          let current;
          const newTokens = [];
          for (const token of state.tokens) {
            if (token.type === "marpit_slide_open") {
              current = token;
              newTokens.push(token);
              if (current.meta && current.meta.marpitHeader) newTokens.push(...createMarginalTokens("header", current.meta.marpitHeader));
            } else if (token.type === "marpit_slide_close") {
              if (current.meta && current.meta.marpitFooter) newTokens.push(...createMarginalTokens("footer", current.meta.marpitFooter));
              newTokens.push(token);
            } else {
              newTokens.push(token);
            }
          }
          state.tokens = newTokens;
        });
      }
      var headerAndFooter = exports.headerAndFooter = (0, _plugin.default)(_headerAndFooter);
      var _default = exports.default = headerAndFooter;
    }
  });

  // node_modules/@marp-team/marpit/lib/helpers/split.js
  var require_split = __commonJS({
    "node_modules/@marp-team/marpit/lib/helpers/split.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = void 0;
      exports.split = split;
      function split(arr, func, keepSplitValue = false) {
        const ret = [[]];
        for (const value of arr) {
          if (func(value)) {
            ret.push(keepSplitValue ? [value] : []);
          } else {
            ret[ret.length - 1].push(value);
          }
        }
        return ret;
      }
      var _default = exports.default = split;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/heading_divider.js
  var require_heading_divider = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/heading_divider.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.headingDivider = exports.default = void 0;
      var _split = require_split();
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _headingDivider(md) {
        const {
          marpit
        } = md;
        md.core.ruler.before("marpit_slide", "marpit_heading_divider", (state) => {
          let target = marpit.options.headingDivider;
          if (marpit.lastGlobalDirectives && Object.prototype.hasOwnProperty.call(marpit.lastGlobalDirectives, "headingDivider")) target = marpit.lastGlobalDirectives.headingDivider;
          if (state.inlineMode || target === false) return;
          if (Number.isInteger(target) && target >= 1 && target <= 6) target = [...Array(target).keys()].map((i) => i + 1);
          if (!Array.isArray(target)) return;
          const splitTag = target.map((i) => `h${i}`);
          const splitFunc = (t) => t.type === "heading_open" && splitTag.includes(t.tag);
          const newTokens = [];
          for (const slideTokens of (0, _split.split)(state.tokens, splitFunc, true)) {
            const [token] = slideTokens;
            if (token && splitFunc(token) && newTokens.some((t) => !t.hidden)) {
              const hr = new state.Token("hr", "", 0);
              hr.hidden = true;
              hr.map = token.map;
              newTokens.push(hr);
            }
            newTokens.push(...slideTokens);
          }
          state.tokens = newTokens;
        });
      }
      var headingDivider = exports.headingDivider = (0, _plugin.default)(_headingDivider);
      var _default = exports.default = headingDivider;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/image/apply.js
  var require_apply3 = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/image/apply.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.applyImage = void 0;
      var _inline_style = _interopRequireDefault(require_inline_style());
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _applyImage(md) {
        md.inline.ruler2.push("marpit_apply_image", ({
          tokens
        }) => {
          for (const token of tokens) {
            if (token.type === "image") {
              const {
                filters,
                height,
                width
              } = token.meta.marpitImage;
              const style = new _inline_style.default(token.attrGet("style"));
              if (width && !width.endsWith("%")) style.set("width", width);
              if (height && !height.endsWith("%")) style.set("height", height);
              if (filters) {
                const filterStyle = [];
                for (const fltrs of filters) filterStyle.push(`${fltrs[0]}(${fltrs[1]})`);
                token.meta.marpitImage.filter = filterStyle.join(" ");
                style.set("filter", token.meta.marpitImage.filter);
              }
              const stringified = style.toString();
              if (stringified) token.attrSet("style", stringified);
            }
          }
        });
      }
      var applyImage = exports.applyImage = (0, _plugin.default)(_applyImage);
      var _default = exports.default = applyImage;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/image/parse.js
  var require_parse4 = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/image/parse.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.parseImage = exports.default = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var escape = (target) => target.replace(/[\\;:()]/g, (matched) => `\\${matched[0].codePointAt(0).toString(16)} `);
      var optionMatchers = /* @__PURE__ */ new Map();
      optionMatchers.set(/^(\d*\.)?\d+%$/, (matches) => ({
        size: matches[0]
      }));
      var normalizeLength = (v) => `${v}${/^(\d*\.)?\d+$/.test(v) ? "px" : ""}`;
      optionMatchers.set(/^w(?:idth)?:((?:\d*\.)?\d+(?:%|ch|cm|em|ex|in|mm|pc|pt|px)?|auto)$/, (matches) => ({
        width: normalizeLength(matches[1])
      }));
      optionMatchers.set(/^h(?:eight)?:((?:\d*\.)?\d+(?:%|ch|cm|em|ex|in|mm|pc|pt|px)?|auto)$/, (matches) => ({
        height: normalizeLength(matches[1])
      }));
      optionMatchers.set(/^blur(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["blur", escape(matches[1] || "10px")]]
      }));
      optionMatchers.set(/^brightness(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["brightness", escape(matches[1] || "1.5")]]
      }));
      optionMatchers.set(/^contrast(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["contrast", escape(matches[1] || "2")]]
      }));
      optionMatchers.set(/^drop-shadow(?::(.+?),(.+?)(?:,(.+?))?(?:,(.+?))?)?$/, (matches, meta) => {
        const args = [];
        for (const arg of matches.slice(1)) {
          if (arg) {
            const colorFunc = arg.match(/^(rgba?|hsla?|hwb|(?:ok)?(?:lab|lch)|color)\((.*)\)$/);
            args.push(colorFunc ? `${colorFunc[1]}(${escape(colorFunc[2])})` : escape(arg));
          }
        }
        return {
          filters: [...meta.filters, ["drop-shadow", args.join(" ") || "0 5px 10px rgba(0,0,0,.4)"]]
        };
      });
      optionMatchers.set(/^grayscale(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["grayscale", escape(matches[1] || "1")]]
      }));
      optionMatchers.set(/^hue-rotate(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["hue-rotate", escape(matches[1] || "180deg")]]
      }));
      optionMatchers.set(/^invert(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["invert", escape(matches[1] || "1")]]
      }));
      optionMatchers.set(/^opacity(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["opacity", escape(matches[1] || ".5")]]
      }));
      optionMatchers.set(/^saturate(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["saturate", escape(matches[1] || "2")]]
      }));
      optionMatchers.set(/^sepia(?::(.+))?$/, (matches, meta) => ({
        filters: [...meta.filters, ["sepia", escape(matches[1] || "1")]]
      }));
      function _parseImage(md) {
        const {
          process: process2
        } = md.core;
        let refCount = 0;
        const finalizeTokenAttr = (token, state) => {
          if (token.type === "inline") {
            for (const t of token.children) finalizeTokenAttr(t, state);
          }
          if (token.type === "image" && token.meta && token.meta.marpitImage) {
            let updatedAlt = "";
            let hasConsumed = false;
            for (const opt of token.meta.marpitImage.options) {
              if (opt.consumed) {
                hasConsumed = true;
              } else {
                updatedAlt += opt.leading + opt.content;
              }
            }
            if (hasConsumed) {
              let newTokens = [];
              md.inline.parse(updatedAlt.trimStart(), state.md, state.env, newTokens);
              token.children = newTokens;
            }
          }
        };
        md.core.process = (state) => {
          try {
            refCount += 1;
            return process2.call(md.core, state);
          } finally {
            refCount -= 1;
            if (refCount === 0) {
              for (const token of state.tokens) finalizeTokenAttr(token, state);
            }
          }
        };
        md.inline.ruler2.push("marpit_parse_image", ({
          tokens
        }) => {
          for (const token of tokens) {
            if (token.type === "image") {
              const optsBase = token.content.split(/(\s+)/);
              let currentIdx = 0;
              let leading = "";
              const options = optsBase.reduce((acc, opt, i) => {
                if (i % 2 === 0 && opt.length > 0) {
                  currentIdx += leading.length;
                  acc.push({
                    content: opt,
                    index: currentIdx,
                    leading,
                    consumed: false
                  });
                  leading = "";
                  currentIdx += opt.length;
                } else {
                  leading += opt;
                }
                return acc;
              }, []);
              const url = token.attrGet("src");
              token.meta = token.meta || {};
              token.meta.marpitImage = {
                ...token.meta.marpitImage || {},
                url: url.toString(),
                options
              };
              for (const opt of options) {
                for (const [regexp, mergeFunc] of optionMatchers) {
                  if (opt.consumed) continue;
                  const matched = opt.content.match(regexp);
                  if (matched) {
                    opt.consumed = true;
                    token.meta.marpitImage = {
                      ...token.meta.marpitImage,
                      ...mergeFunc(matched, {
                        filters: [],
                        ...token.meta.marpitImage
                      })
                    };
                  }
                }
              }
            }
          }
        });
      }
      var parseImage = exports.parseImage = (0, _plugin.default)(_parseImage);
      var _default = exports.default = parseImage;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/image.js
  var require_image = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/image.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.image = exports.default = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      var _apply = _interopRequireDefault(require_apply3());
      var _parse = _interopRequireDefault(require_parse4());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _image(md) {
        (0, _parse.default)(md);
        (0, _apply.default)(md);
      }
      var image = exports.image = (0, _plugin.default)(_image);
      var _default = exports.default = image;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/inline_svg.js
  var require_inline_svg = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/inline_svg.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.inlineSVG = exports.default = void 0;
      var _split = require_split();
      var _wrap_tokens = require_wrap_tokens();
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _inlineSVG(md) {
        const {
          marpit
        } = md;
        md.core.ruler.after("marpit_directives_parse", "marpit_inline_svg", (state) => {
          if (!(marpit.inlineSVGOptions && marpit.inlineSVGOptions.enabled) || state.inlineMode) return;
          const {
            themeSet,
            lastGlobalDirectives
          } = marpit;
          const w = themeSet.getThemeProp(lastGlobalDirectives.theme, "widthPixel");
          const h = themeSet.getThemeProp(lastGlobalDirectives.theme, "heightPixel");
          const newTokens = [];
          for (const tokens of (0, _split.split)(state.tokens, (t) => t.meta && t.meta.marpitSlideElement === 1, true)) {
            if (tokens.length > 0) {
              for (const t of tokens) if (t.meta && t.meta.marpitSlideElement) delete t.meta.marpitSlideElement;
              newTokens.push(...(0, _wrap_tokens.wrapTokens)(state.Token, "marpit_inline_svg", {
                tag: "svg",
                "data-marpit-svg": "",
                viewBox: `0 0 ${w} ${h}`,
                open: {
                  meta: {
                    marpitSlideElement: 1
                  }
                },
                close: {
                  meta: {
                    marpitSlideElement: -1
                  }
                }
              }, (0, _wrap_tokens.wrapTokens)(state.Token, "marpit_inline_svg_content", {
                tag: "foreignObject",
                width: w,
                height: h
              }, tokens)));
            }
          }
          state.tokens = newTokens;
        });
      }
      var inlineSVG = exports.inlineSVG = (0, _plugin.default)(_inlineSVG);
      var _default = exports.default = inlineSVG;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/slide.js
  var require_slide = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/slide.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.slide = exports.defaultAnchorCallback = exports.default = void 0;
      var _split = require_split();
      var _wrap_tokens = require_wrap_tokens();
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var defaultAnchorCallback = (i) => `${i + 1}`;
      exports.defaultAnchorCallback = defaultAnchorCallback;
      function _slide(md, opts = {}) {
        const anchor = opts.anchor === void 0 ? true : opts.anchor;
        const anchorCallback = (() => {
          if (typeof anchor === "function") return anchor;
          if (anchor) return defaultAnchorCallback;
          return () => void 0;
        })();
        md.core.ruler.push("marpit_slide", (state) => {
          if (state.inlineMode) return;
          const splittedTokens = (0, _split.split)(state.tokens, (t) => t.type === "hr" && t.level === 0, true);
          const {
            length: marpitSlideTotal
          } = splittedTokens;
          state.tokens = splittedTokens.reduce((arr, slideTokens, marpitSlide) => {
            const firstHr = slideTokens[0] && slideTokens[0].type === "hr" ? slideTokens[0] : void 0;
            const mapTarget = firstHr || slideTokens.find((t) => t.map);
            return [...arr, ...(0, _wrap_tokens.wrapTokens)(state.Token, "marpit_slide", {
              ...opts.attributes || {},
              tag: "section",
              id: anchorCallback(marpitSlide),
              open: {
                block: true,
                meta: {
                  marpitSlide,
                  marpitSlideTotal,
                  marpitSlideElement: 1
                },
                map: mapTarget ? mapTarget.map : [0, 1]
              },
              close: {
                block: true,
                meta: {
                  marpitSlide,
                  marpitSlideTotal,
                  marpitSlideElement: -1
                }
              }
            }, slideTokens.slice(firstHr ? 1 : 0))];
          }, []);
        });
      }
      var slide = exports.slide = (0, _plugin.default)(_slide);
      var _default = exports.default = slide;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/slide_container.js
  var require_slide_container = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/slide_container.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.slideContainer = exports.default = void 0;
      var _split = require_split();
      var _wrap_array = require_wrap_array();
      var _wrap_tokens = require_wrap_tokens();
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _slideContainer(md) {
        const containers = (0, _wrap_array.wrapArray)(md.marpit.options.slideContainer);
        if (!containers) return;
        const target = [...containers].reverse();
        md.core.ruler.push("marpit_slide_containers", (state) => {
          if (state.inlineMode) return;
          const newTokens = [];
          for (const tokens of (0, _split.split)(state.tokens, (t) => t.meta && t.meta.marpitSlideElement === 1, true)) {
            if (tokens.length > 0) newTokens.push(...target.reduce((slides, conts) => (0, _wrap_tokens.wrapTokens)(state.Token, "marpit_slide_containers", conts, slides), tokens));
          }
          state.tokens = newTokens;
        });
      }
      var slideContainer = exports.slideContainer = (0, _plugin.default)(_slideContainer);
      var _default = exports.default = slideContainer;
    }
  });

  // node_modules/@marp-team/marpit/lib/helpers/postcss_plugin.js
  var require_postcss_plugin = __commonJS({
    "node_modules/@marp-team/marpit/lib/helpers/postcss_plugin.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = void 0;
      exports.plugin = plugin;
      function plugin(name, func) {
        return Object.defineProperty(function interface_(...args) {
          const retFunc = func.apply(this, args);
          return Object.defineProperty(typeof retFunc === "function" ? {
            Once: retFunc
          } : retFunc, "postcssPlugin", {
            value: name
          });
        }, "postcss", {
          value: true
        });
      }
      var _default = exports.default = plugin;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/style/assign.js
  var require_assign = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/style/assign.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.assign = void 0;
      var _postcss = _interopRequireDefault(require_postcss());
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var uniqKeyChars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789";
      var uniqKeyCharsLength = uniqKeyChars.length;
      var generateScopeAttr = (uniqKey) => `data-marpit-scope-${uniqKey}`;
      var generateUniqKey = (length = 8) => {
        let ret = "";
        for (let i = 0; i < length; i += 1) ret += uniqKeyChars[Math.floor(Math.random() * uniqKeyCharsLength)];
        return ret;
      };
      var injectScopePostCSSplugin = (0, _postcss_plugin.default)("marpit-style-assign-postcss-inject-scope", (key, keyframeSet) => (css) => css.each(function inject(node) {
        const {
          type,
          name
        } = node;
        if (type === "atrule") {
          if (name === "keyframes" && node.params) {
            keyframeSet.add(node.params);
            node.params += `-${key}`;
          } else if (name === "media" || name === "supports") {
            node.each(inject);
          }
        } else if (type === "rule") {
          node.selectors = node.selectors.map((selector) => {
            const injectSelector = /^section(?![\w-])/.test(selector) ? selector.slice(7) : ` ${selector}`;
            return `section[${generateScopeAttr(key)}]${injectSelector}`;
          });
        }
      }));
      var scopeKeyframesPostCSSPlugin = (0, _postcss_plugin.default)("marpit-style-assign-postcss-scope-keyframes", (key, keyframeSet) => (css) => {
        if (keyframeSet.size === 0) return;
        const keyframeMatcher = new RegExp(`\\b(${[...keyframeSet.values()].map((kf) => kf.replace(/[.*+\-?^${}()|[\]\\]/g, "\\$&")).join("|")})(?!\\()\\b`);
        css.walkDecls(/^animation(-name)?$/, (decl) => {
          decl.value = decl.value.replace(keyframeMatcher, (kf) => `${kf}-${key}`);
        });
      });
      function _assign(md) {
        const {
          marpit
        } = md;
        md.core.ruler.after("marpit_slide", "marpit_style_assign", (state) => {
          if (state.inlineMode) return;
          const directives = marpit.lastGlobalDirectives || {};
          marpit.lastStyles = directives.style ? [directives.style] : [];
          let current;
          for (const token of state.tokens) {
            if (token.meta && token.meta.marpitSlideElement === 1) {
              current = token;
            } else if (token.meta && token.meta.marpitSlideElement === -1) {
              if (current.meta && current.meta.marpitStyleScoped) {
                const {
                  key,
                  keyframeSet,
                  styles
                } = current.meta.marpitStyleScoped;
                const processor = (0, _postcss.default)([scopeKeyframesPostCSSPlugin(key, keyframeSet)]);
                current.meta.marpitStyleScoped.styles = styles.map((style) => {
                  try {
                    return processor.process(style).css;
                  } catch {
                    return style;
                  }
                });
                marpit.lastStyles.push(...current.meta.marpitStyleScoped.styles);
              }
              current = void 0;
            } else if (token.type === "marpit_style") {
              const {
                content
              } = token;
              const {
                marpitStyleScoped
              } = token.meta || {};
              if (current && marpitStyleScoped) {
                current.meta = current.meta || {};
                current.meta.marpitStyleScoped = current.meta.marpitStyleScoped || {};
                let {
                  key
                } = current.meta.marpitStyleScoped;
                if (!key) {
                  key = generateUniqKey();
                  current.meta.marpitStyleScoped.key = key;
                  current.attrSet(generateScopeAttr(key), "");
                }
                current.meta.marpitStyleScoped.styles = current.meta.marpitStyleScoped.styles || [];
                current.meta.marpitStyleScoped.keyframeSet = current.meta.marpitStyleScoped.keyframeSet || /* @__PURE__ */ new Set();
                const processor = (0, _postcss.default)([injectScopePostCSSplugin(key, current.meta.marpitStyleScoped.keyframeSet)]);
                try {
                  current.meta.marpitStyleScoped.styles.push(processor.process(content).css);
                } catch {
                }
              } else if (content) {
                marpit.lastStyles.push(content);
              }
            }
          }
        });
      }
      var assign = exports.assign = (0, _plugin.default)(_assign);
      var _default = exports.default = assign;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/style/parse.js
  var require_parse5 = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/style/parse.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.parse = exports.default = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var styleMatcher = /<style([\s\S]*?)>([\s\S]*?)<\/style>/i;
      var styleMatcherOpening = /^<style(?=(\s|>|$))/i;
      var styleMatcherClosing = /<\/style>/i;
      var styleMatcherScoped = /\bscoped\b/i;
      function _parse(md) {
        md.block.ruler.before("html_block", "marpit_style_parse", (state, startLine, endLine, silent) => {
          let pos = state.bMarks[startLine] + state.tShift[startLine];
          if (state.src.charCodeAt(pos) !== 60) return false;
          let max = state.eMarks[startLine];
          let line = state.src.slice(pos, max);
          if (!styleMatcherOpening.test(line)) return false;
          if (silent) return true;
          let nextLine = startLine + 1;
          if (!styleMatcherClosing.test(line)) {
            while (nextLine < endLine) {
              if (state.sCount[nextLine] < state.blkIndent) break;
              pos = state.bMarks[nextLine] + state.tShift[nextLine];
              max = state.eMarks[nextLine];
              line = state.src.slice(pos, max);
              nextLine += 1;
              if (styleMatcherClosing.test(line)) break;
            }
          }
          state.line = nextLine;
          const token = state.push("marpit_style", "", 0);
          token.map = [startLine, nextLine];
          token.markup = state.getLines(startLine, nextLine, state.blkIndent, true);
          token.meta = {};
          token.hidden = true;
          const matchedContent = styleMatcher.exec(token.markup);
          if (matchedContent) {
            const [, attrStr, contentStr] = matchedContent;
            token.content = contentStr.trim();
            token.meta.marpitStyleScoped = styleMatcherScoped.test(attrStr.trim());
          }
          return true;
        });
      }
      var parse = exports.parse = (0, _plugin.default)(_parse);
      var _default = exports.default = parse;
    }
  });

  // node_modules/@marp-team/marpit/lib/markdown/sweep.js
  var require_sweep = __commonJS({
    "node_modules/@marp-team/marpit/lib/markdown/sweep.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.sweep = exports.default = void 0;
      var _plugin = _interopRequireDefault(require_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      function _sweep(md) {
        md.core.ruler.after("inline", "marpit_sweep", (state) => {
          if (state.inlineMode) return;
          for (const token of state.tokens) {
            if (token.type === "html_block" && token.content.match(/^\s*$/) || token.type === "inline" && token.children.filter((t) => !(t.hidden || t.type === "softbreak")).every((t) => t.type === "text" && t.content.match(/^\s*$/))) token.hidden = true;
          }
        });
        md.core.ruler.push("marpit_sweep_paragraph", (state) => {
          if (state.inlineMode) return;
          const current = {
            open: [],
            tokens: {}
          };
          for (const token of state.tokens) {
            if (token.type === "inline" && token.hidden) {
              token.type = "marpit_hidden_inline";
            } else if (token.type === "paragraph_open") {
              current.open.push(token);
              current.tokens[token] = [];
            } else if (token.type === "paragraph_close") {
              const openToken = current.open.pop();
              if (current.tokens[openToken].every((t) => t.hidden)) {
                openToken.hidden = true;
                token.hidden = true;
              }
            } else {
              const len = current.open.length;
              if (len > 0) current.tokens[current.open[len - 1]].push(token);
            }
          }
        });
      }
      var sweep = exports.sweep = (0, _plugin.default)(_sweep);
      var _default = exports.default = sweep;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/advanced_background.js
  var require_advanced_background = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/advanced_background.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.advancedBackground = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var advancedBackground = exports.advancedBackground = (0, _postcss_plugin.default)("marpit-postcss-advanced-background", () => (css) => {
        css.last.after(`
section[data-marpit-advanced-background="background"] {
  columns: initial !important;
  display: block !important;
  padding: 0 !important;
}

section[data-marpit-advanced-background="background"]::before,
section[data-marpit-advanced-background="background"]::after,
section[data-marpit-advanced-background="content"]::before,
section[data-marpit-advanced-background="content"]::after {
  display: none !important;
}

section[data-marpit-advanced-background="background"] > div[data-marpit-advanced-background-container] {
  all: initial;
  display: flex;
  flex-direction: row;
  height: 100%;
  overflow: hidden;
  width: 100%;
}

section[data-marpit-advanced-background="background"] > div[data-marpit-advanced-background-container][data-marpit-advanced-background-direction="vertical"] {
  flex-direction: column;
}

section[data-marpit-advanced-background="background"][data-marpit-advanced-background-split] > div[data-marpit-advanced-background-container] {
  width: var(--marpit-advanced-background-split, 50%);
}

section[data-marpit-advanced-background="background"][data-marpit-advanced-background-split="right"] > div[data-marpit-advanced-background-container] {
  margin-left: calc(100% - var(--marpit-advanced-background-split, 50%));
}

section[data-marpit-advanced-background="background"] > div[data-marpit-advanced-background-container] > figure {
  all: initial;
  background-position: center;
  background-repeat: no-repeat;
  background-size: cover;
  flex: auto;
  margin: 0;
}

section[data-marpit-advanced-background="background"] > div[data-marpit-advanced-background-container] > figure > figcaption {
	position: absolute;
  border: 0;
  clip: rect(0, 0, 0, 0);
  height: 1px;
  margin: -1px;
  overflow: hidden;
  padding: 0;
  white-space: nowrap;
  width: 1px;
}

section[data-marpit-advanced-background="content"],
section[data-marpit-advanced-background="pseudo"] {
  background: transparent !important;
}

section[data-marpit-advanced-background="pseudo"],
:marpit-container > svg[data-marpit-svg] > foreignObject[data-marpit-advanced-background="pseudo"] {
  pointer-events: none !important;
}

section[data-marpit-advanced-background-split] {
  width: 100%;
  height: 100%;
}
`.trim());
      });
      var _default = exports.default = advancedBackground;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/after.js
  var require_after = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/after.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.after = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var after = exports.after = (0, _postcss_plugin.default)("marpit-pack-after", (afterStyle) => (css) => css.last.after(afterStyle));
      var _default = exports.default = after;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/before.js
  var require_before = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/before.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = exports.before = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var before = exports.before = (0, _postcss_plugin.default)("marpit-pack-before", (beforeStyle) => (css) => css.first.before(beforeStyle));
      var _default = exports.default = before;
    }
  });

  // node_modules/cssesc/cssesc.js
  var require_cssesc = __commonJS({
    "node_modules/cssesc/cssesc.js"(exports, module) {
      "use strict";
      var object = {};
      var hasOwnProperty = object.hasOwnProperty;
      var merge = function merge2(options, defaults) {
        if (!options) {
          return defaults;
        }
        var result = {};
        for (var key in defaults) {
          result[key] = hasOwnProperty.call(options, key) ? options[key] : defaults[key];
        }
        return result;
      };
      var regexAnySingleEscape = /[ -,\.\/:-@\[-\^`\{-~]/;
      var regexSingleEscape = /[ -,\.\/:-@\[\]\^`\{-~]/;
      var regexExcessiveSpaces = /(^|\\+)?(\\[A-F0-9]{1,6})\x20(?![a-fA-F0-9\x20])/g;
      var cssesc = function cssesc2(string, options) {
        options = merge(options, cssesc2.options);
        if (options.quotes != "single" && options.quotes != "double") {
          options.quotes = "single";
        }
        var quote = options.quotes == "double" ? '"' : "'";
        var isIdentifier = options.isIdentifier;
        var firstChar = string.charAt(0);
        var output = "";
        var counter = 0;
        var length = string.length;
        while (counter < length) {
          var character = string.charAt(counter++);
          var codePoint = character.charCodeAt();
          var value = void 0;
          if (codePoint < 32 || codePoint > 126) {
            if (codePoint >= 55296 && codePoint <= 56319 && counter < length) {
              var extra = string.charCodeAt(counter++);
              if ((extra & 64512) == 56320) {
                codePoint = ((codePoint & 1023) << 10) + (extra & 1023) + 65536;
              } else {
                counter--;
              }
            }
            value = "\\" + codePoint.toString(16).toUpperCase() + " ";
          } else {
            if (options.escapeEverything) {
              if (regexAnySingleEscape.test(character)) {
                value = "\\" + character;
              } else {
                value = "\\" + codePoint.toString(16).toUpperCase() + " ";
              }
            } else if (/[\t\n\f\r\x0B]/.test(character)) {
              value = "\\" + codePoint.toString(16).toUpperCase() + " ";
            } else if (character == "\\" || !isIdentifier && (character == '"' && quote == character || character == "'" && quote == character) || isIdentifier && regexSingleEscape.test(character)) {
              value = "\\" + character;
            } else {
              value = character;
            }
          }
          output += value;
        }
        if (isIdentifier) {
          if (/^-[-\d]/.test(output)) {
            output = "\\-" + output.slice(1);
          } else if (/\d/.test(firstChar)) {
            output = "\\3" + firstChar + " " + output.slice(1);
          }
        }
        output = output.replace(regexExcessiveSpaces, function($0, $1, $2) {
          if ($1 && $1.length % 2) {
            return $0;
          }
          return ($1 || "") + $2;
        });
        if (!isIdentifier && options.wrap) {
          return quote + output + quote;
        }
        return output;
      };
      cssesc.options = {
        "escapeEverything": false,
        "isIdentifier": false,
        "quotes": "single",
        "wrap": false
      };
      cssesc.version = "3.0.0";
      module.exports = cssesc;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/container_query.js
  var require_container_query = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/container_query.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.postprocess = exports.default = exports.containerQuery = void 0;
      var _cssesc = _interopRequireDefault(require_cssesc());
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var reservedNames = ["none", "inherit", "initial", "revert", "revert-layer", "unset"];
      var marpitContainerQueryPseudoMatcher = /\bsection:marpit-container-query\b/g;
      var containerQuery = exports.containerQuery = (0, _postcss_plugin.default)("marpit-postcss-container-query", (containerName = void 0, escape = true) => (css) => {
        const containerNames = (Array.isArray(containerName) ? containerName : [containerName]).filter((name) => name && !reservedNames.includes(name));
        const containerNameDeclaration = containerNames.length > 0 ? `
  container-name: ${containerNames.map((name) => escape ? (0, _cssesc.default)(name.toString(), {
          isIdentifier: true
        }) : name.toString()).join(" ")};` : "";
        const style = `
section:marpit-container-query {
  container-type: size;${containerNameDeclaration}
}
`.trim();
        if (css.first) {
          css.first.before(style);
        } else {
          css.append(style);
        }
      });
      var postprocess = exports.postprocess = (0, _postcss_plugin.default)("marpit-postcss-container-query-postprocess", () => (css) => css.walkRules(marpitContainerQueryPseudoMatcher, (rule) => {
        rule.selectors = rule.selectors.map((selector) => selector.replace(marpitContainerQueryPseudoMatcher, ":where(section)"));
      }));
      var _default = exports.default = containerQuery;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/import/hoisting.js
  var require_hoisting = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/import/hoisting.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.importHoisting = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var importHoisting = exports.importHoisting = (0, _postcss_plugin.default)("marpit-postcss-import-hoisting", () => (css) => {
        const hoisted = {
          charset: void 0,
          imports: []
        };
        css.walkAtRules((rule) => {
          if (rule.name === "charset") {
            rule.remove();
            if (!hoisted.charset) hoisted.charset = rule;
          } else if (rule.name === "import") {
            hoisted.imports.push(rule.remove());
          }
        });
        const {
          first
        } = css;
        [hoisted.charset, ...hoisted.imports].filter((r) => r).forEach((rule, idx) => {
          const prependRule = idx === 0 ? rule.clone({
            raws: {
              before: void 0
            }
          }) : rule;
          first.before(prependRule);
        });
      });
      var _default = exports.default = importHoisting;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/import/parse.js
  var require_parse6 = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/import/parse.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.importParse = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var importParse = exports.importParse = (0, _postcss_plugin.default)("marpit-postcss-import-parse", () => (css, {
        result
      }) => {
        const imports = {
          import: [],
          importTheme: []
        };
        let allowImport = true;
        css.walk((node) => {
          if (node.type === "atrule") {
            const push = (target) => {
              const [quote] = node.params;
              if (quote !== '"' && quote !== "'") return;
              const splitValue = node.params.slice(1).split(quote);
              let value = "";
              splitValue.every((v) => {
                if (v.endsWith("\\")) {
                  value = `${value}${v.slice(0, -1)}${quote}`;
                  return true;
                }
                value = `${value}${v}`;
                return false;
              });
              node.marpitImportParse = value;
              target.push({
                node,
                value
              });
            };
            if (allowImport) {
              if (node.name === "import") {
                push(imports.import);
              } else if (node.name !== "charset") {
                allowImport = false;
              }
            }
            if (node.name === "import-theme" && node.parent.type === "root") {
              push(imports.importTheme);
            }
          } else if (node.type !== "comment") {
            allowImport = false;
          }
        });
        result.marpitImport = [...imports.importTheme, ...imports.import];
      });
      var _default = exports.default = importParse;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/import/replace.js
  var require_replace = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/import/replace.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.importReplace = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      var _parse = _interopRequireDefault(require_parse6());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var importReplace = (themeSet, importedThemes = []) => (0, _postcss_plugin.default)("marpit-postcss-import-replace", () => ({
        plugins: [(0, _parse.default)(), (0, _postcss_plugin.default)("marpit-postcss-import-replace-processor", () => (css, {
          postcss
        }) => {
          const prepends = [];
          css.walk((node) => {
            const name = node.marpitImportParse;
            if (name) {
              const theme = themeSet.get(name);
              if (theme) {
                if (importedThemes.includes(name)) throw new Error(`Circular "${name}" theme import is detected.`);
                const processed = postcss([importReplace(themeSet, [...importedThemes, name])]).process(theme.css);
                if (node.name === "import") {
                  node.replaceWith(processed.root);
                } else {
                  node.remove();
                  prepends.unshift(processed.root);
                }
              }
            }
          });
          for (const root of prepends) css.first.before(root);
        })()]
      }));
      exports.importReplace = importReplace;
      var _default = exports.default = importReplace;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/import/suppress.js
  var require_suppress = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/import/suppress.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.importSuppress = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      var _parse = _interopRequireDefault(require_parse6());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var importSuppress = exports.importSuppress = (0, _postcss_plugin.default)("marpit-postcss-import-suppress", (themeSet) => ({
        plugins: [(0, _parse.default)(), (0, _postcss_plugin.default)("marpit-postcss-import-suppress", () => (css) => {
          css.walk((node) => {
            if (node.marpitImportParse && themeSet.has(node.marpitImportParse)) node.replaceWith(`${node.raw("before")}/* ${node.toString()}; */`);
          });
        })()]
      }));
      var _default = exports.default = importSuppress;
    }
  });

  // node_modules/postcss-selector-parser/dist/util/unesc.js
  var require_unesc = __commonJS({
    "node_modules/postcss-selector-parser/dist/util/unesc.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = unesc;
      function gobbleHex(str) {
        var lower = str.toLowerCase();
        var hex = "";
        for (var i = 0; i < 6 && lower[i] !== void 0; i++) {
          var code = lower.charCodeAt(i);
          var valid = code >= 97 && code <= 102 || code >= 48 && code <= 57;
          if (!valid) {
            break;
          }
          hex += lower[i];
        }
        if (hex.length === 0) {
          return void 0;
        }
        var consumed = hex.length;
        var next = str[consumed];
        if (next === " " || next === "	" || next === "\n" || next === "\r" || next === "\f") {
          consumed += next === "\r" && str[consumed + 1] === "\n" ? 2 : 1;
        }
        var codePoint = parseInt(hex, 16);
        var isSurrogate = codePoint >= 55296 && codePoint <= 57343;
        if (isSurrogate || codePoint === 0 || codePoint > 1114111) {
          return ["\uFFFD", consumed];
        }
        return [String.fromCodePoint(codePoint), consumed];
      }
      var CONTAINS_ESCAPE = /\\/;
      function unesc(str) {
        var needToProcess = CONTAINS_ESCAPE.test(str);
        if (!needToProcess) {
          return str;
        }
        var ret = "";
        for (var i = 0; i < str.length; i++) {
          if (str[i] === "\\") {
            var gobbled = gobbleHex(str.slice(i + 1, i + 9));
            if (gobbled !== void 0) {
              ret += gobbled[0];
              i += gobbled[1];
              continue;
            }
            if (str[i + 1] === "\\") {
              ret += "\\";
              i++;
              continue;
            }
            if (str.length === i + 1) {
              ret += str[i];
            }
            continue;
          }
          ret += str[i];
        }
        return ret;
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/util/getProp.js
  var require_getProp = __commonJS({
    "node_modules/postcss-selector-parser/dist/util/getProp.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = getProp;
      function getProp(obj) {
        var props = [];
        for (var _i = 1; _i < arguments.length; _i++) {
          props[_i - 1] = arguments[_i];
        }
        while (props.length > 0) {
          var prop = props.shift();
          if (!obj[prop]) {
            return void 0;
          }
          obj = obj[prop];
        }
        return obj;
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/util/ensureObject.js
  var require_ensureObject = __commonJS({
    "node_modules/postcss-selector-parser/dist/util/ensureObject.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = ensureObject;
      function ensureObject(obj) {
        var props = [];
        for (var _i = 1; _i < arguments.length; _i++) {
          props[_i - 1] = arguments[_i];
        }
        while (props.length > 0) {
          var prop = props.shift();
          if (!obj[prop]) {
            obj[prop] = {};
          }
          obj = obj[prop];
        }
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/util/stripComments.js
  var require_stripComments = __commonJS({
    "node_modules/postcss-selector-parser/dist/util/stripComments.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = stripComments;
      function stripComments(str) {
        var s = "";
        var commentStart = str.indexOf("/*");
        var lastEnd = 0;
        while (commentStart >= 0) {
          s = s + str.slice(lastEnd, commentStart);
          var commentEnd = str.indexOf("*/", commentStart + 2);
          if (commentEnd < 0) {
            return s;
          }
          lastEnd = commentEnd + 2;
          commentStart = str.indexOf("/*", lastEnd);
        }
        s = s + str.slice(lastEnd);
        return s;
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/util/maxNestingDepth.js
  var require_maxNestingDepth = __commonJS({
    "node_modules/postcss-selector-parser/dist/util/maxNestingDepth.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.MAX_NESTING_DEPTH = void 0;
      exports.default = resolveMaxNestingDepth;
      exports.MAX_NESTING_DEPTH = 256;
      function resolveMaxNestingDepth(value) {
        return Number.isSafeInteger(value) && value >= 0 ? value : exports.MAX_NESTING_DEPTH;
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/util/maxInputLength.js
  var require_maxInputLength = __commonJS({
    "node_modules/postcss-selector-parser/dist/util/maxInputLength.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = resolveMaxInputLength;
      function resolveMaxInputLength(value) {
        if (value === void 0 || value === Infinity) {
          return Infinity;
        }
        if (Number.isSafeInteger(value) && value >= 0) {
          return value;
        }
        throw new TypeError("maxInputLength must be a non-negative integer or Infinity, received ".concat(String(value), "."));
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/util/index.js
  var require_util = __commonJS({
    "node_modules/postcss-selector-parser/dist/util/index.js"(exports) {
      "use strict";
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.resolveMaxInputLength = exports.MAX_NESTING_DEPTH = exports.resolveMaxNestingDepth = exports.stripComments = exports.ensureObject = exports.getProp = exports.unesc = void 0;
      var unesc_1 = require_unesc();
      Object.defineProperty(exports, "unesc", { enumerable: true, get: function() {
        return __importDefault(unesc_1).default;
      } });
      var getProp_1 = require_getProp();
      Object.defineProperty(exports, "getProp", { enumerable: true, get: function() {
        return __importDefault(getProp_1).default;
      } });
      var ensureObject_1 = require_ensureObject();
      Object.defineProperty(exports, "ensureObject", { enumerable: true, get: function() {
        return __importDefault(ensureObject_1).default;
      } });
      var stripComments_1 = require_stripComments();
      Object.defineProperty(exports, "stripComments", { enumerable: true, get: function() {
        return __importDefault(stripComments_1).default;
      } });
      var maxNestingDepth_1 = require_maxNestingDepth();
      Object.defineProperty(exports, "resolveMaxNestingDepth", { enumerable: true, get: function() {
        return __importDefault(maxNestingDepth_1).default;
      } });
      Object.defineProperty(exports, "MAX_NESTING_DEPTH", { enumerable: true, get: function() {
        return maxNestingDepth_1.MAX_NESTING_DEPTH;
      } });
      var maxInputLength_1 = require_maxInputLength();
      Object.defineProperty(exports, "resolveMaxInputLength", { enumerable: true, get: function() {
        return __importDefault(maxInputLength_1).default;
      } });
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/node.js
  var require_node2 = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/node.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      var util_1 = require_util();
      var cloneNode = function(obj, parent, depth) {
        if (depth === void 0) {
          depth = 0;
        }
        if (depth > util_1.MAX_NESTING_DEPTH) {
          throw new Error("Cannot clone selector: nesting depth exceeds the maximum of ".concat(util_1.MAX_NESTING_DEPTH, "."));
        }
        if (typeof obj !== "object" || obj === null) {
          return obj;
        }
        var cloned = new obj.constructor();
        for (var i in obj) {
          if (!obj.hasOwnProperty(i)) {
            continue;
          }
          var value = obj[i];
          var type = typeof value;
          if (i === "parent" && type === "object") {
            if (parent) {
              cloned[i] = parent;
            }
          } else if (value instanceof Array) {
            cloned[i] = value.map(function(j) {
              return cloneNode(j, cloned, depth + 1);
            });
          } else {
            cloned[i] = cloneNode(value, cloned, depth + 1);
          }
        }
        return cloned;
      };
      var Node = (
        /** @class */
        (function() {
          function Node2(opts) {
            if (opts === void 0) {
              opts = {};
            }
            Object.assign(this, opts);
            this.spaces = this.spaces || {};
            this.spaces.before = this.spaces.before || "";
            this.spaces.after = this.spaces.after || "";
          }
          Node2.prototype.remove = function() {
            if (this.parent) {
              this.parent.removeChild(this);
            }
            this.parent = void 0;
            return this;
          };
          Node2.prototype.replaceWith = function() {
            if (this.parent) {
              for (var index in arguments) {
                this.parent.insertBefore(this, arguments[index]);
              }
              this.remove();
            }
            return this;
          };
          Node2.prototype.next = function() {
            return this.parent.at(this.parent.index(this) + 1);
          };
          Node2.prototype.prev = function() {
            return this.parent.at(this.parent.index(this) - 1);
          };
          Node2.prototype.clone = function(overrides) {
            if (overrides === void 0) {
              overrides = {};
            }
            var cloned = cloneNode(this);
            for (var name in overrides) {
              cloned[name] = overrides[name];
            }
            return cloned;
          };
          Node2.prototype.appendToPropertyAndEscape = function(name, value, valueEscaped) {
            if (!this.raws) {
              this.raws = {};
            }
            var originalValue = this[name];
            var originalEscaped = this.raws[name];
            this[name] = originalValue + value;
            if (originalEscaped || valueEscaped !== value) {
              this.raws[name] = (originalEscaped || originalValue) + valueEscaped;
            } else {
              delete this.raws[name];
            }
          };
          Node2.prototype.setPropertyAndEscape = function(name, value, valueEscaped) {
            if (!this.raws) {
              this.raws = {};
            }
            this[name] = value;
            this.raws[name] = valueEscaped;
          };
          Node2.prototype.setPropertyWithoutEscape = function(name, value) {
            this[name] = value;
            if (this.raws) {
              delete this.raws[name];
            }
          };
          Node2.prototype.isAtPosition = function(line, column) {
            if (this.source && this.source.start && this.source.end) {
              if (this.source.start.line > line) {
                return false;
              }
              if (this.source.end.line < line) {
                return false;
              }
              if (this.source.start.line === line && this.source.start.column > column) {
                return false;
              }
              if (this.source.end.line === line && this.source.end.column < column) {
                return false;
              }
              return true;
            }
            return void 0;
          };
          Node2.prototype.stringifyProperty = function(name) {
            return this.raws && this.raws[name] || this[name];
          };
          Object.defineProperty(Node2.prototype, "rawSpaceBefore", {
            get: function() {
              var rawSpace = this.raws && this.raws.spaces && this.raws.spaces.before;
              if (rawSpace === void 0) {
                rawSpace = this.spaces && this.spaces.before;
              }
              return rawSpace || "";
            },
            set: function(raw) {
              (0, util_1.ensureObject)(this, "raws", "spaces");
              this.raws.spaces.before = raw;
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Node2.prototype, "rawSpaceAfter", {
            get: function() {
              var rawSpace = this.raws && this.raws.spaces && this.raws.spaces.after;
              if (rawSpace === void 0) {
                rawSpace = this.spaces.after;
              }
              return rawSpace || "";
            },
            set: function(raw) {
              (0, util_1.ensureObject)(this, "raws", "spaces");
              this.raws.spaces.after = raw;
            },
            enumerable: false,
            configurable: true
          });
          Node2.prototype.valueToString = function() {
            return String(this.stringifyProperty("value"));
          };
          Node2.prototype.toString = function() {
            return [this.rawSpaceBefore, this.valueToString(), this.rawSpaceAfter].join("");
          };
          Node2.prototype._stringify = function() {
            return this.toString();
          };
          return Node2;
        })()
      );
      exports.default = Node;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/types.js
  var require_types = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/types.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.UNIVERSAL = exports.ATTRIBUTE = exports.CLASS = exports.COMBINATOR = exports.COMMENT = exports.ID = exports.NESTING = exports.PSEUDO = exports.ROOT = exports.SELECTOR = exports.STRING = exports.TAG = void 0;
      exports.TAG = "tag";
      exports.STRING = "string";
      exports.SELECTOR = "selector";
      exports.ROOT = "root";
      exports.PSEUDO = "pseudo";
      exports.NESTING = "nesting";
      exports.ID = "id";
      exports.COMMENT = "comment";
      exports.COMBINATOR = "combinator";
      exports.CLASS = "class";
      exports.ATTRIBUTE = "attribute";
      exports.UNIVERSAL = "universal";
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/container.js
  var require_container3 = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/container.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __createBinding = exports && exports.__createBinding || (Object.create ? (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        var desc = Object.getOwnPropertyDescriptor(m, k);
        if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
          desc = { enumerable: true, get: function() {
            return m[k];
          } };
        }
        Object.defineProperty(o, k2, desc);
      }) : (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        o[k2] = m[k];
      }));
      var __setModuleDefault = exports && exports.__setModuleDefault || (Object.create ? (function(o, v) {
        Object.defineProperty(o, "default", { enumerable: true, value: v });
      }) : function(o, v) {
        o["default"] = v;
      });
      var __importStar = exports && exports.__importStar || /* @__PURE__ */ (function() {
        var ownKeys = function(o) {
          ownKeys = Object.getOwnPropertyNames || function(o2) {
            var ar = [];
            for (var k in o2) if (Object.prototype.hasOwnProperty.call(o2, k)) ar[ar.length] = k;
            return ar;
          };
          return ownKeys(o);
        };
        return function(mod) {
          if (mod && mod.__esModule) return mod;
          var result = {};
          if (mod != null) {
            for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
          }
          __setModuleDefault(result, mod);
          return result;
        };
      })();
      var __values = exports && exports.__values || function(o) {
        var s = typeof Symbol === "function" && Symbol.iterator, m = s && o[s], i = 0;
        if (m) return m.call(o);
        if (o && typeof o.length === "number") return {
          next: function() {
            if (o && i >= o.length) o = void 0;
            return { value: o && o[i++], done: !o };
          }
        };
        throw new TypeError(s ? "Object is not iterable." : "Symbol.iterator is not defined.");
      };
      var __read = exports && exports.__read || function(o, n) {
        var m = typeof Symbol === "function" && o[Symbol.iterator];
        if (!m) return o;
        var i = m.call(o), r, ar = [], e;
        try {
          while ((n === void 0 || n-- > 0) && !(r = i.next()).done) ar.push(r.value);
        } catch (error) {
          e = { error };
        } finally {
          try {
            if (r && !r.done && (m = i["return"])) m.call(i);
          } finally {
            if (e) throw e.error;
          }
        }
        return ar;
      };
      var __spreadArray = exports && exports.__spreadArray || function(to, from, pack) {
        if (pack || arguments.length === 2) for (var i = 0, l = from.length, ar; i < l; i++) {
          if (ar || !(i in from)) {
            if (!ar) ar = Array.prototype.slice.call(from, 0, i);
            ar[i] = from[i];
          }
        }
        return to.concat(ar || Array.prototype.slice.call(from));
      };
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var util_1 = require_util();
      var node_1 = __importDefault(require_node2());
      var types = __importStar(require_types());
      var Container = (
        /** @class */
        (function(_super) {
          __extends(Container2, _super);
          function Container2(opts) {
            var _this = _super.call(this, opts) || this;
            if (!_this.nodes) {
              _this.nodes = [];
            }
            return _this;
          }
          Container2.prototype.append = function(selector) {
            selector.parent = this;
            this.nodes.push(selector);
            return this;
          };
          Container2.prototype.prepend = function(selector) {
            selector.parent = this;
            this.nodes.unshift(selector);
            for (var id in this.indexes) {
              this.indexes[id]++;
            }
            return this;
          };
          Container2.prototype.at = function(index) {
            return this.nodes[index];
          };
          Container2.prototype.index = function(child) {
            if (typeof child === "number") {
              return child;
            }
            return this.nodes.indexOf(child);
          };
          Object.defineProperty(Container2.prototype, "first", {
            get: function() {
              return this.at(0);
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Container2.prototype, "last", {
            get: function() {
              return this.at(this.length - 1);
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Container2.prototype, "length", {
            get: function() {
              return this.nodes.length;
            },
            enumerable: false,
            configurable: true
          });
          Container2.prototype.removeChild = function(child) {
            child = this.index(child);
            this.at(child).parent = void 0;
            this.nodes.splice(child, 1);
            var index;
            for (var id in this.indexes) {
              index = this.indexes[id];
              if (index >= child) {
                this.indexes[id] = index - 1;
              }
            }
            return this;
          };
          Container2.prototype.removeAll = function() {
            var e_1, _a;
            try {
              for (var _b = __values(this.nodes), _c = _b.next(); !_c.done; _c = _b.next()) {
                var node = _c.value;
                node.parent = void 0;
              }
            } catch (e_1_1) {
              e_1 = { error: e_1_1 };
            } finally {
              try {
                if (_c && !_c.done && (_a = _b.return)) _a.call(_b);
              } finally {
                if (e_1) throw e_1.error;
              }
            }
            this.nodes = [];
            return this;
          };
          Container2.prototype.empty = function() {
            return this.removeAll();
          };
          Container2.prototype.insertAfter = function(oldNode, newNode) {
            var _a;
            newNode.parent = this;
            var oldIndex = this.index(oldNode);
            var resetNode = [];
            for (var i = 2; i < arguments.length; i++) {
              arguments[i].parent = this;
              resetNode.push(arguments[i]);
            }
            (_a = this.nodes).splice.apply(_a, __spreadArray([oldIndex + 1, 0, newNode], __read(resetNode), false));
            newNode.parent = this;
            var index;
            for (var id in this.indexes) {
              index = this.indexes[id];
              if (oldIndex < index) {
                this.indexes[id] = index + arguments.length - 1;
              }
            }
            return this;
          };
          Container2.prototype.insertBefore = function(oldNode, newNode) {
            var _a;
            newNode.parent = this;
            var oldIndex = this.index(oldNode);
            var resetNode = [];
            for (var i = 2; i < arguments.length; i++) {
              arguments[i].parent = this;
              resetNode.push(arguments[i]);
            }
            (_a = this.nodes).splice.apply(_a, __spreadArray([oldIndex, 0, newNode], __read(resetNode), false));
            newNode.parent = this;
            var index;
            for (var id in this.indexes) {
              index = this.indexes[id];
              if (index >= oldIndex) {
                this.indexes[id] = index + arguments.length - 1;
              }
            }
            return this;
          };
          Container2.prototype._findChildAtPosition = function(line, col) {
            var found = void 0;
            this.each(function(node) {
              if (node.atPosition) {
                var foundChild = node.atPosition(line, col);
                if (foundChild) {
                  found = foundChild;
                  return false;
                }
              } else if (node.isAtPosition(line, col)) {
                found = node;
                return false;
              }
            });
            return found;
          };
          Container2.prototype.atPosition = function(line, col) {
            if (this.isAtPosition(line, col)) {
              return this._findChildAtPosition(line, col) || this;
            } else {
              return void 0;
            }
          };
          Container2.prototype._inferEndPosition = function() {
            if (this.last && this.last.source && this.last.source.end) {
              this.source = this.source || {};
              this.source.end = this.source.end || {};
              Object.assign(this.source.end, this.last.source.end);
            }
          };
          Container2.prototype.each = function(callback) {
            if (!this.lastEach) {
              this.lastEach = 0;
            }
            if (!this.indexes) {
              this.indexes = {};
            }
            this.lastEach++;
            var id = this.lastEach;
            this.indexes[id] = 0;
            if (!this.length) {
              return void 0;
            }
            var index, result;
            while (this.indexes[id] < this.length) {
              index = this.indexes[id];
              result = callback(this.at(index), index);
              if (result === false) {
                break;
              }
              this.indexes[id] += 1;
            }
            delete this.indexes[id];
            if (result === false) {
              return false;
            }
          };
          Container2.prototype.walk = function(callback, depth) {
            if (depth === void 0) {
              depth = 0;
            }
            if (depth > util_1.MAX_NESTING_DEPTH) {
              throw new Error("Cannot walk selector: nesting depth exceeds the maximum of ".concat(util_1.MAX_NESTING_DEPTH, "."));
            }
            return this.each(function(node, i) {
              var result = callback(node, i);
              if (result !== false && node.length) {
                result = node.walk(callback, depth + 1);
              }
              if (result === false) {
                return false;
              }
            });
          };
          Container2.prototype.walkAttributes = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.ATTRIBUTE) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.walkClasses = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.CLASS) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.walkCombinators = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.COMBINATOR) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.walkComments = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.COMMENT) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.walkIds = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.ID) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.walkNesting = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.NESTING) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.walkPseudos = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.PSEUDO) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.walkTags = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.TAG) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.walkUniversals = function(callback) {
            var _this = this;
            return this.walk(function(selector) {
              if (selector.type === types.UNIVERSAL) {
                return callback.call(_this, selector);
              }
            });
          };
          Container2.prototype.split = function(callback) {
            var _this = this;
            var current = [];
            return this.reduce(function(memo, node, index) {
              var split = callback.call(_this, node);
              current.push(node);
              if (split) {
                memo.push(current);
                current = [];
              } else if (index === _this.length - 1) {
                memo.push(current);
              }
              return memo;
            }, []);
          };
          Container2.prototype.map = function(callback) {
            return this.nodes.map(callback);
          };
          Container2.prototype.reduce = function(callback, memo) {
            return this.nodes.reduce(callback, memo);
          };
          Container2.prototype.every = function(callback) {
            return this.nodes.every(callback);
          };
          Container2.prototype.some = function(callback) {
            return this.nodes.some(callback);
          };
          Container2.prototype.filter = function(callback) {
            return this.nodes.filter(callback);
          };
          Container2.prototype.sort = function(callback) {
            return this.nodes.sort(callback);
          };
          Container2.prototype.toString = function(options) {
            if (options === void 0) {
              options = {};
            }
            return this._stringify(options, 0, (0, util_1.resolveMaxNestingDepth)(options.maxNestingDepth));
          };
          Container2.prototype._stringify = function(options, depth, max) {
            var _this = this;
            var str = this.map(function(child) {
              return _this._stringifyChild(child, options, depth, max);
            }).join("");
            return [this.rawSpaceBefore, str, this.rawSpaceAfter].join("");
          };
          Container2.prototype._stringifyChild = function(child, options, depth, max) {
            return typeof child._stringify === "function" ? child._stringify(options, depth, max) : String(child);
          };
          return Container2;
        })(node_1.default)
      );
      exports.default = Container;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/root.js
  var require_root2 = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/root.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var container_1 = __importDefault(require_container3());
      var types_1 = require_types();
      var Root = (
        /** @class */
        (function(_super) {
          __extends(Root2, _super);
          function Root2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.ROOT;
            return _this;
          }
          Root2.prototype._stringify = function(options, depth, max) {
            var _this = this;
            var str = this.reduce(function(memo, selector) {
              memo.push(_this._stringifyChild(selector, options, depth, max));
              return memo;
            }, []).join(",");
            if (this.trailingComma) {
              str += ",";
            }
            return [this.rawSpaceBefore, str, this.rawSpaceAfter].join("");
          };
          Root2.prototype.error = function(message, options) {
            if (this._error) {
              return this._error(message, options);
            } else {
              return new Error(message);
            }
          };
          Object.defineProperty(Root2.prototype, "errorGenerator", {
            set: function(handler) {
              this._error = handler;
            },
            enumerable: false,
            configurable: true
          });
          return Root2;
        })(container_1.default)
      );
      exports.default = Root;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/selector.js
  var require_selector = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/selector.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var container_1 = __importDefault(require_container3());
      var types_1 = require_types();
      var Selector = (
        /** @class */
        (function(_super) {
          __extends(Selector2, _super);
          function Selector2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.SELECTOR;
            return _this;
          }
          return Selector2;
        })(container_1.default)
      );
      exports.default = Selector;
    }
  });

  // node_modules/postcss-selector-parser/dist/util/cssesc.js
  var require_cssesc2 = __commonJS({
    "node_modules/postcss-selector-parser/dist/util/cssesc.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = cssesc;
      var DEFAULTS = {
        escapeEverything: false,
        isIdentifier: false,
        quotes: "single",
        wrap: false
      };
      var hasOwnProperty = Object.prototype.hasOwnProperty;
      function merge(options, defaults) {
        if (!options) {
          return defaults;
        }
        var result = {};
        for (var key in defaults) {
          result[key] = hasOwnProperty.call(options, key) ? options[key] : defaults[key];
        }
        return result;
      }
      var regexAnySingleEscape = /[ -,./:-@[-^`{-~]/;
      var regexSingleEscape = /[ -,./:-@[\]^`{-~]/;
      var BACKSLASH = 92;
      var SPACE = 32;
      function isUpperHex(code) {
        return code >= 48 && code <= 57 || code >= 65 && code <= 70;
      }
      function isHexOrSpace(code) {
        return isUpperHex(code) || code >= 97 && code <= 102 || code === SPACE;
      }
      function removeExcessiveSpaces(output) {
        var length = output.length;
        var result = "";
        var copied = 0;
        var i = 0;
        while (i < length) {
          if (output.charCodeAt(i) !== BACKSLASH) {
            i++;
            continue;
          }
          var runEnd = i + 1;
          while (runEnd < length && output.charCodeAt(runEnd) === BACKSLASH) {
            runEnd++;
          }
          var hexEnd = runEnd;
          while (hexEnd < length && hexEnd - runEnd < 7 && isUpperHex(output.charCodeAt(hexEnd))) {
            hexEnd++;
          }
          var hexLength = hexEnd - runEnd;
          if (hexLength >= 1 && hexLength <= 6 && output.charCodeAt(hexEnd) === SPACE && !isHexOrSpace(output.charCodeAt(hexEnd + 1))) {
            if ((runEnd - i - 1) % 2 === 0) {
              result += output.slice(copied, hexEnd);
              copied = hexEnd + 1;
            }
            i = hexEnd + 1;
          } else {
            i = runEnd;
          }
        }
        return copied === 0 ? output : result + output.slice(copied);
      }
      function cssesc(string, options) {
        options = merge(options, DEFAULTS);
        if (options.quotes !== "single" && options.quotes !== "double") {
          options.quotes = "single";
        }
        var quote = options.quotes === "double" ? '"' : "'";
        var isIdentifier = options.isIdentifier;
        var firstChar = string.charAt(0);
        var output = "";
        var counter = 0;
        var length = string.length;
        while (counter < length) {
          var character = string.charAt(counter++);
          var codePoint = character.charCodeAt(0);
          var value = void 0;
          if (codePoint < 32 || codePoint > 126) {
            if (codePoint >= 55296 && codePoint <= 56319 && counter < length) {
              var extra = string.charCodeAt(counter++);
              if ((extra & 64512) === 56320) {
                codePoint = ((codePoint & 1023) << 10) + (extra & 1023) + 65536;
              } else {
                counter--;
              }
            }
            value = "\\" + codePoint.toString(16).toUpperCase() + " ";
          } else {
            if (options.escapeEverything) {
              if (regexAnySingleEscape.test(character)) {
                value = "\\" + character;
              } else {
                value = "\\" + codePoint.toString(16).toUpperCase() + " ";
              }
            } else if (character === "\\" || !isIdentifier && (character === '"' && quote === character || character === "'" && quote === character) || isIdentifier && regexSingleEscape.test(character)) {
              value = "\\" + character;
            } else {
              value = character;
            }
          }
          output += value;
        }
        if (isIdentifier) {
          if (/^-[-\d]/.test(output)) {
            output = "\\-" + output.slice(1);
          } else if (/\d/.test(firstChar)) {
            output = "\\3" + firstChar + " " + output.slice(1);
          }
        }
        output = removeExcessiveSpaces(output);
        if (!isIdentifier && options.wrap) {
          return quote + output + quote;
        }
        return output;
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/className.js
  var require_className = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/className.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var cssesc_1 = __importDefault(require_cssesc2());
      var util_1 = require_util();
      var node_1 = __importDefault(require_node2());
      var types_1 = require_types();
      var ClassName = (
        /** @class */
        (function(_super) {
          __extends(ClassName2, _super);
          function ClassName2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.CLASS;
            _this._constructed = true;
            return _this;
          }
          Object.defineProperty(ClassName2.prototype, "value", {
            get: function() {
              return this._value;
            },
            set: function(v) {
              if (this._constructed) {
                var escaped = (0, cssesc_1.default)(v, { isIdentifier: true });
                if (escaped !== v) {
                  (0, util_1.ensureObject)(this, "raws");
                  this.raws.value = escaped;
                } else if (this.raws) {
                  delete this.raws.value;
                }
              }
              this._value = v;
            },
            enumerable: false,
            configurable: true
          });
          ClassName2.prototype.valueToString = function() {
            return "." + _super.prototype.valueToString.call(this);
          };
          return ClassName2;
        })(node_1.default)
      );
      exports.default = ClassName;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/comment.js
  var require_comment3 = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/comment.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var node_1 = __importDefault(require_node2());
      var types_1 = require_types();
      var Comment = (
        /** @class */
        (function(_super) {
          __extends(Comment2, _super);
          function Comment2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.COMMENT;
            return _this;
          }
          return Comment2;
        })(node_1.default)
      );
      exports.default = Comment;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/id.js
  var require_id = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/id.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var node_1 = __importDefault(require_node2());
      var types_1 = require_types();
      var ID = (
        /** @class */
        (function(_super) {
          __extends(ID2, _super);
          function ID2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.ID;
            return _this;
          }
          ID2.prototype.valueToString = function() {
            return "#" + _super.prototype.valueToString.call(this);
          };
          return ID2;
        })(node_1.default)
      );
      exports.default = ID;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/namespace.js
  var require_namespace = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/namespace.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var cssesc_1 = __importDefault(require_cssesc2());
      var util_1 = require_util();
      var node_1 = __importDefault(require_node2());
      var Namespace = (
        /** @class */
        (function(_super) {
          __extends(Namespace2, _super);
          function Namespace2() {
            return _super !== null && _super.apply(this, arguments) || this;
          }
          Object.defineProperty(Namespace2.prototype, "namespace", {
            get: function() {
              return this._namespace;
            },
            set: function(namespace) {
              if (namespace === true || namespace === "*" || namespace === "&") {
                this._namespace = namespace;
                if (this.raws) {
                  delete this.raws.namespace;
                }
                return;
              }
              var escaped = (0, cssesc_1.default)(namespace, { isIdentifier: true });
              this._namespace = namespace;
              if (escaped !== namespace) {
                (0, util_1.ensureObject)(this, "raws");
                this.raws.namespace = escaped;
              } else if (this.raws) {
                delete this.raws.namespace;
              }
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Namespace2.prototype, "ns", {
            get: function() {
              return this._namespace;
            },
            set: function(namespace) {
              this.namespace = namespace;
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Namespace2.prototype, "namespaceString", {
            get: function() {
              if (this.namespace) {
                var ns = this.stringifyProperty("namespace");
                if (ns === true) {
                  return "";
                } else {
                  return ns;
                }
              } else {
                return "";
              }
            },
            enumerable: false,
            configurable: true
          });
          Namespace2.prototype.qualifiedName = function(value) {
            if (this.namespace) {
              return "".concat(this.namespaceString, "|").concat(value);
            } else {
              return value;
            }
          };
          Namespace2.prototype.valueToString = function() {
            return this.qualifiedName(_super.prototype.valueToString.call(this));
          };
          return Namespace2;
        })(node_1.default)
      );
      exports.default = Namespace;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/tag.js
  var require_tag = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/tag.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var namespace_1 = __importDefault(require_namespace());
      var types_1 = require_types();
      var Tag = (
        /** @class */
        (function(_super) {
          __extends(Tag2, _super);
          function Tag2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.TAG;
            return _this;
          }
          return Tag2;
        })(namespace_1.default)
      );
      exports.default = Tag;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/string.js
  var require_string = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/string.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String2(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var node_1 = __importDefault(require_node2());
      var types_1 = require_types();
      var String2 = (
        /** @class */
        (function(_super) {
          __extends(String3, _super);
          function String3(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.STRING;
            return _this;
          }
          return String3;
        })(node_1.default)
      );
      exports.default = String2;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/pseudo.js
  var require_pseudo = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/pseudo.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var container_1 = __importDefault(require_container3());
      var types_1 = require_types();
      var Pseudo = (
        /** @class */
        (function(_super) {
          __extends(Pseudo2, _super);
          function Pseudo2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.PSEUDO;
            return _this;
          }
          Pseudo2.prototype._stringify = function(options, depth, max) {
            var _this = this;
            if (depth >= max) {
              throw new Error("Cannot serialize selector: nesting depth exceeds the maximum of ".concat(max, "."));
            }
            var params = this.length ? "(" + this.map(function(child) {
              return _this._stringifyChild(child, options, depth + 1, max);
            }).join(",") + ")" : "";
            return [this.rawSpaceBefore, this.stringifyProperty("value"), params, this.rawSpaceAfter].join("");
          };
          return Pseudo2;
        })(container_1.default)
      );
      exports.default = Pseudo;
    }
  });

  // node_modules/util-deprecate/browser.js
  var require_browser = __commonJS({
    "node_modules/util-deprecate/browser.js"(exports, module) {
      module.exports = deprecate;
      function deprecate(fn, msg) {
        if (config("noDeprecation")) {
          return fn;
        }
        var warned = false;
        function deprecated() {
          if (!warned) {
            if (config("throwDeprecation")) {
              throw new Error(msg);
            } else if (config("traceDeprecation")) {
              console.trace(msg);
            } else {
              console.warn(msg);
            }
            warned = true;
          }
          return fn.apply(this, arguments);
        }
        return deprecated;
      }
      function config(name) {
        try {
          if (!global.localStorage) return false;
        } catch (_) {
          return false;
        }
        var val = global.localStorage[name];
        if (null == val) return false;
        return String(val).toLowerCase() === "true";
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/attribute.js
  var require_attribute = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/attribute.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      var _a;
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.unescapeValue = unescapeValue;
      var cssesc_1 = __importDefault(require_cssesc2());
      var unesc_1 = __importDefault(require_unesc());
      var namespace_1 = __importDefault(require_namespace());
      var types_1 = require_types();
      var deprecate = require_browser();
      var WRAPPED_IN_QUOTES = /^('|")([^]*)\1$/;
      var warnOfDeprecatedValueAssignment = deprecate(function() {
      }, "Assigning an attribute a value containing characters that might need to be escaped is deprecated. Call attribute.setValue() instead.");
      var warnOfDeprecatedQuotedAssignment = deprecate(function() {
      }, "Assigning attr.quoted is deprecated and has no effect. Assign to attr.quoteMark instead.");
      var warnOfDeprecatedConstructor = deprecate(function() {
      }, "Constructing an Attribute selector with a value without specifying quoteMark is deprecated. Note: The value should be unescaped now.");
      function unescapeValue(value) {
        var deprecatedUsage = false;
        var quoteMark = null;
        var unescaped = value;
        var m = unescaped.match(WRAPPED_IN_QUOTES);
        if (m) {
          quoteMark = m[1];
          unescaped = m[2];
        }
        unescaped = (0, unesc_1.default)(unescaped);
        if (unescaped !== value) {
          deprecatedUsage = true;
        }
        return {
          deprecatedUsage,
          unescaped,
          quoteMark
        };
      }
      function handleDeprecatedContructorOpts(opts) {
        if (opts.quoteMark !== void 0) {
          return opts;
        }
        if (opts.value === void 0) {
          return opts;
        }
        warnOfDeprecatedConstructor();
        var _a2 = unescapeValue(opts.value), quoteMark = _a2.quoteMark, unescaped = _a2.unescaped;
        if (!opts.raws) {
          opts.raws = {};
        }
        if (opts.raws.value === void 0) {
          opts.raws.value = opts.value;
        }
        opts.value = unescaped;
        opts.quoteMark = quoteMark;
        return opts;
      }
      var Attribute = (
        /** @class */
        (function(_super) {
          __extends(Attribute2, _super);
          function Attribute2(opts) {
            if (opts === void 0) {
              opts = {};
            }
            var _this = _super.call(this, handleDeprecatedContructorOpts(opts)) || this;
            _this.type = types_1.ATTRIBUTE;
            _this.raws = _this.raws || {};
            Object.defineProperty(_this.raws, "unquoted", {
              get: deprecate(function() {
                return _this.value;
              }, "attr.raws.unquoted is deprecated. Call attr.value instead."),
              set: deprecate(function() {
                return _this.value;
              }, "Setting attr.raws.unquoted is deprecated and has no effect. attr.value is unescaped by default now.")
            });
            _this._constructed = true;
            return _this;
          }
          Attribute2.prototype.getQuotedValue = function(options) {
            if (options === void 0) {
              options = {};
            }
            var quoteMark = this._determineQuoteMark(options);
            var cssescopts = CSSESC_QUOTE_OPTIONS[quoteMark];
            var escaped = (0, cssesc_1.default)(this._value, cssescopts);
            return escaped;
          };
          Attribute2.prototype._determineQuoteMark = function(options) {
            return options.smart ? this.smartQuoteMark(options) : this.preferredQuoteMark(options);
          };
          Attribute2.prototype.setValue = function(value, options) {
            if (options === void 0) {
              options = {};
            }
            this._value = value;
            this._quoteMark = this._determineQuoteMark(options);
            this._syncRawValue();
          };
          Attribute2.prototype.smartQuoteMark = function(options) {
            var v = this.value;
            var numSingleQuotes = v.replace(/[^']/g, "").length;
            var numDoubleQuotes = v.replace(/[^"]/g, "").length;
            if (numSingleQuotes + numDoubleQuotes === 0) {
              var escaped = (0, cssesc_1.default)(v, { isIdentifier: true });
              if (escaped === v) {
                return Attribute2.NO_QUOTE;
              } else {
                var pref = this.preferredQuoteMark(options);
                if (pref === Attribute2.NO_QUOTE) {
                  var quote = this.quoteMark || options.quoteMark || Attribute2.DOUBLE_QUOTE;
                  var opts = CSSESC_QUOTE_OPTIONS[quote];
                  var quoteValue = (0, cssesc_1.default)(v, opts);
                  if (quoteValue.length < escaped.length) {
                    return quote;
                  }
                }
                return pref;
              }
            } else if (numDoubleQuotes === numSingleQuotes) {
              return this.preferredQuoteMark(options);
            } else if (numDoubleQuotes < numSingleQuotes) {
              return Attribute2.DOUBLE_QUOTE;
            } else {
              return Attribute2.SINGLE_QUOTE;
            }
          };
          Attribute2.prototype.preferredQuoteMark = function(options) {
            var quoteMark = options.preferCurrentQuoteMark ? this.quoteMark : options.quoteMark;
            if (quoteMark === void 0) {
              quoteMark = options.preferCurrentQuoteMark ? options.quoteMark : this.quoteMark;
            }
            if (quoteMark === void 0) {
              quoteMark = Attribute2.DOUBLE_QUOTE;
            }
            return quoteMark;
          };
          Object.defineProperty(Attribute2.prototype, "quoted", {
            get: function() {
              var qm = this.quoteMark;
              return qm === "'" || qm === '"';
            },
            set: function(value) {
              warnOfDeprecatedQuotedAssignment();
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Attribute2.prototype, "quoteMark", {
            /**
             * returns a single (`'`) or double (`"`) quote character if the value is quoted.
             * returns `null` if the value is not quoted.
             * returns `undefined` if the quotation state is unknown (this can happen when
             * the attribute is constructed without specifying a quote mark.)
             */
            get: function() {
              return this._quoteMark;
            },
            /**
             * Set the quote mark to be used by this attribute's value.
             * If the quote mark changes, the raw (escaped) value at `attr.raws.value` of the attribute
             * value is updated accordingly.
             *
             * @param {"'" | '"' | null} quoteMark The quote mark or `null` if the value should be unquoted.
             */
            set: function(quoteMark) {
              if (!this._constructed) {
                this._quoteMark = quoteMark;
                return;
              }
              if (this._quoteMark !== quoteMark) {
                this._quoteMark = quoteMark;
                this._syncRawValue();
              }
            },
            enumerable: false,
            configurable: true
          });
          Attribute2.prototype._syncRawValue = function() {
            var rawValue = (0, cssesc_1.default)(this._value, CSSESC_QUOTE_OPTIONS[this.quoteMark]);
            if (rawValue === this._value) {
              if (this.raws) {
                delete this.raws.value;
              }
            } else {
              this.raws.value = rawValue;
            }
          };
          Object.defineProperty(Attribute2.prototype, "qualifiedAttribute", {
            get: function() {
              return this.qualifiedName(this.raws.attribute || this.attribute);
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Attribute2.prototype, "insensitiveFlag", {
            get: function() {
              return this.insensitive ? "i" : "";
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Attribute2.prototype, "sensitiveFlag", {
            get: function() {
              return this.sensitive ? "s" : "";
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Attribute2.prototype, "value", {
            get: function() {
              return this._value;
            },
            /**
             * Before 3.0, the value had to be set to an escaped value including any wrapped
             * quote marks. In 3.0, the semantics of `Attribute.value` changed so that the value
             * is unescaped during parsing and any quote marks are removed.
             *
             * Because the ambiguity of this semantic change, if you set `attr.value = newValue`,
             * a deprecation warning is raised when the new value contains any characters that would
             * require escaping (including if it contains wrapped quotes).
             *
             * Instead, you should call `attr.setValue(newValue, opts)` and pass options that describe
             * how the new value is quoted.
             */
            set: function(v) {
              if (this._constructed) {
                var _a2 = unescapeValue(v), deprecatedUsage = _a2.deprecatedUsage, unescaped = _a2.unescaped, quoteMark = _a2.quoteMark;
                if (deprecatedUsage) {
                  warnOfDeprecatedValueAssignment();
                }
                if (unescaped === this._value && quoteMark === this._quoteMark) {
                  return;
                }
                this._value = unescaped;
                this._quoteMark = quoteMark;
                this._syncRawValue();
              } else {
                this._value = v;
              }
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Attribute2.prototype, "insensitive", {
            get: function() {
              return this._insensitive;
            },
            /**
             * Set the case insensitive flag.
             * If the case insensitive flag changes, the raw (escaped) value at `attr.raws.insensitiveFlag`
             * of the attribute is updated accordingly.
             *
             * The two case sensitivity flags are mutually exclusive, so setting this flag
             * clears `attr.sensitive` and any `s`/`S` in `attr.raws.sensitiveFlag`.
             *
             * @param {true | false} insensitive true if the attribute should match case-insensitively.
             */
            set: function(insensitive) {
              if (insensitive) {
                this.sensitive = false;
              } else if (this.raws && (this.raws.insensitiveFlag === "I" || this.raws.insensitiveFlag === "i")) {
                this.raws.insensitiveFlag = void 0;
              }
              this._insensitive = insensitive;
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Attribute2.prototype, "sensitive", {
            get: function() {
              return this._sensitive;
            },
            /**
             * Set the explicit case sensitive flag (Selectors Level 4 `s`).
             * If the case sensitive flag changes, the raw (escaped) value at `attr.raws.sensitiveFlag`
             * of the attribute is updated accordingly.
             *
             * The two case sensitivity flags are mutually exclusive, so setting this flag
             * clears `attr.insensitive` and any `i`/`I` in `attr.raws.insensitiveFlag`.
             *
             * @param {true | false} sensitive true if the attribute should match case-sensitively.
             */
            set: function(sensitive) {
              if (sensitive) {
                this.insensitive = false;
              } else if (this.raws && (this.raws.sensitiveFlag === "S" || this.raws.sensitiveFlag === "s")) {
                this.raws.sensitiveFlag = void 0;
              }
              this._sensitive = sensitive;
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Attribute2.prototype, "attribute", {
            get: function() {
              return this._attribute;
            },
            set: function(name) {
              this._handleEscapes("attribute", name);
              this._attribute = name;
            },
            enumerable: false,
            configurable: true
          });
          Attribute2.prototype._handleEscapes = function(prop, value) {
            if (this._constructed) {
              var escaped = (0, cssesc_1.default)(value, { isIdentifier: true });
              if (escaped !== value) {
                this.raws[prop] = escaped;
              } else {
                delete this.raws[prop];
              }
            }
          };
          Attribute2.prototype._spacesFor = function(name) {
            var attrSpaces = { before: "", after: "" };
            var spaces = this.spaces[name] || {};
            var rawSpaces = this.raws.spaces && this.raws.spaces[name] || {};
            return Object.assign(attrSpaces, spaces, rawSpaces);
          };
          Attribute2.prototype._stringFor = function(name, spaceName, concat) {
            if (spaceName === void 0) {
              spaceName = name;
            }
            if (concat === void 0) {
              concat = defaultAttrConcat;
            }
            var attrSpaces = this._spacesFor(spaceName);
            return concat(this.stringifyProperty(name), attrSpaces);
          };
          Attribute2.prototype.offsetOf = function(name) {
            var count = 1;
            var attributeSpaces = this._spacesFor("attribute");
            count += attributeSpaces.before.length;
            if (name === "namespace" || name === "ns") {
              return this.namespace ? count : -1;
            }
            if (name === "attributeNS") {
              return count;
            }
            count += this.namespaceString.length;
            if (this.namespace) {
              count += 1;
            }
            if (name === "attribute") {
              return count;
            }
            count += this.stringifyProperty("attribute").length;
            count += attributeSpaces.after.length;
            var operatorSpaces = this._spacesFor("operator");
            count += operatorSpaces.before.length;
            var operator = this.stringifyProperty("operator");
            if (name === "operator") {
              return operator ? count : -1;
            }
            count += operator.length;
            count += operatorSpaces.after.length;
            var valueSpaces = this._spacesFor("value");
            count += valueSpaces.before.length;
            var value = this.stringifyProperty("value");
            if (name === "value") {
              return value ? count : -1;
            }
            count += value.length;
            count += valueSpaces.after.length;
            var insensitiveSpaces = this._spacesFor("insensitive");
            count += insensitiveSpaces.before.length;
            if (name === "insensitive") {
              return this.insensitive ? count : -1;
            }
            if (name === "sensitive") {
              return this.sensitive ? count : -1;
            }
            return -1;
          };
          Attribute2.prototype.toString = function() {
            var _this = this;
            var selector = [this.rawSpaceBefore, "["];
            selector.push(this._stringFor("qualifiedAttribute", "attribute"));
            if (this.operator && (this.value || this.value === "")) {
              selector.push(this._stringFor("operator"));
              selector.push(this._stringFor("value"));
              var flagProperty = this.sensitive ? "sensitiveFlag" : "insensitiveFlag";
              selector.push(this._stringFor(flagProperty, "insensitive", function(attrValue, attrSpaces) {
                if (attrValue.length > 0 && !_this.quoted && attrSpaces.before.length === 0 && !(_this.spaces.value && _this.spaces.value.after)) {
                  attrSpaces.before = " ";
                }
                return defaultAttrConcat(attrValue, attrSpaces);
              }));
            }
            selector.push("]");
            selector.push(this.rawSpaceAfter);
            return selector.join("");
          };
          Attribute2.NO_QUOTE = null;
          Attribute2.SINGLE_QUOTE = "'";
          Attribute2.DOUBLE_QUOTE = '"';
          return Attribute2;
        })(namespace_1.default)
      );
      exports.default = Attribute;
      var CSSESC_QUOTE_OPTIONS = (_a = {
        "'": { quotes: "single", wrap: true },
        '"': { quotes: "double", wrap: true }
      }, _a[null] = { isIdentifier: true }, _a);
      function defaultAttrConcat(attrValue, attrSpaces) {
        return "".concat(attrSpaces.before).concat(attrValue).concat(attrSpaces.after);
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/universal.js
  var require_universal = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/universal.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var namespace_1 = __importDefault(require_namespace());
      var types_1 = require_types();
      var Universal = (
        /** @class */
        (function(_super) {
          __extends(Universal2, _super);
          function Universal2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.UNIVERSAL;
            _this.value = "*";
            return _this;
          }
          return Universal2;
        })(namespace_1.default)
      );
      exports.default = Universal;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/combinator.js
  var require_combinator = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/combinator.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var node_1 = __importDefault(require_node2());
      var types_1 = require_types();
      var Combinator = (
        /** @class */
        (function(_super) {
          __extends(Combinator2, _super);
          function Combinator2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.COMBINATOR;
            _this._constructed = true;
            return _this;
          }
          Object.defineProperty(Combinator2.prototype, "value", {
            get: function() {
              return this._value;
            },
            set: function(value) {
              if (this._constructed && this.raws) {
                delete this.raws.value;
              }
              this._value = value;
            },
            enumerable: false,
            configurable: true
          });
          return Combinator2;
        })(node_1.default)
      );
      exports.default = Combinator;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/nesting.js
  var require_nesting = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/nesting.js"(exports) {
      "use strict";
      var __extends = exports && exports.__extends || /* @__PURE__ */ (function() {
        var extendStatics = function(d, b) {
          extendStatics = Object.setPrototypeOf || { __proto__: [] } instanceof Array && function(d2, b2) {
            d2.__proto__ = b2;
          } || function(d2, b2) {
            for (var p in b2) if (Object.prototype.hasOwnProperty.call(b2, p)) d2[p] = b2[p];
          };
          return extendStatics(d, b);
        };
        return function(d, b) {
          if (typeof b !== "function" && b !== null)
            throw new TypeError("Class extends value " + String(b) + " is not a constructor or null");
          extendStatics(d, b);
          function __() {
            this.constructor = d;
          }
          d.prototype = b === null ? Object.create(b) : (__.prototype = b.prototype, new __());
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var node_1 = __importDefault(require_node2());
      var types_1 = require_types();
      var Nesting = (
        /** @class */
        (function(_super) {
          __extends(Nesting2, _super);
          function Nesting2(opts) {
            var _this = _super.call(this, opts) || this;
            _this.type = types_1.NESTING;
            _this.value = "&";
            return _this;
          }
          return Nesting2;
        })(node_1.default)
      );
      exports.default = Nesting;
    }
  });

  // node_modules/postcss-selector-parser/dist/sortAscending.js
  var require_sortAscending = __commonJS({
    "node_modules/postcss-selector-parser/dist/sortAscending.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.default = sortAscending;
      function sortAscending(list) {
        return list.sort(function(a, b) {
          return a - b;
        });
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/tokenTypes.js
  var require_tokenTypes = __commonJS({
    "node_modules/postcss-selector-parser/dist/tokenTypes.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.combinator = exports.word = exports.comment = exports.str = exports.tab = exports.newline = exports.feed = exports.cr = exports.backslash = exports.bang = exports.slash = exports.doubleQuote = exports.singleQuote = exports.space = exports.greaterThan = exports.pipe = exports.equals = exports.plus = exports.caret = exports.tilde = exports.dollar = exports.closeSquare = exports.openSquare = exports.closeParenthesis = exports.openParenthesis = exports.semicolon = exports.colon = exports.comma = exports.at = exports.asterisk = exports.ampersand = void 0;
      exports.ampersand = 38;
      exports.asterisk = 42;
      exports.at = 64;
      exports.comma = 44;
      exports.colon = 58;
      exports.semicolon = 59;
      exports.openParenthesis = 40;
      exports.closeParenthesis = 41;
      exports.openSquare = 91;
      exports.closeSquare = 93;
      exports.dollar = 36;
      exports.tilde = 126;
      exports.caret = 94;
      exports.plus = 43;
      exports.equals = 61;
      exports.pipe = 124;
      exports.greaterThan = 62;
      exports.space = 32;
      exports.singleQuote = 39;
      exports.doubleQuote = 34;
      exports.slash = 47;
      exports.bang = 33;
      exports.backslash = 92;
      exports.cr = 13;
      exports.feed = 12;
      exports.newline = 10;
      exports.tab = 9;
      exports.str = exports.singleQuote;
      exports.comment = -1;
      exports.word = -2;
      exports.combinator = -3;
    }
  });

  // node_modules/postcss-selector-parser/dist/tokenize.js
  var require_tokenize2 = __commonJS({
    "node_modules/postcss-selector-parser/dist/tokenize.js"(exports) {
      "use strict";
      var __createBinding = exports && exports.__createBinding || (Object.create ? (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        var desc = Object.getOwnPropertyDescriptor(m, k);
        if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
          desc = { enumerable: true, get: function() {
            return m[k];
          } };
        }
        Object.defineProperty(o, k2, desc);
      }) : (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        o[k2] = m[k];
      }));
      var __setModuleDefault = exports && exports.__setModuleDefault || (Object.create ? (function(o, v) {
        Object.defineProperty(o, "default", { enumerable: true, value: v });
      }) : function(o, v) {
        o["default"] = v;
      });
      var __importStar = exports && exports.__importStar || /* @__PURE__ */ (function() {
        var ownKeys = function(o) {
          ownKeys = Object.getOwnPropertyNames || function(o2) {
            var ar = [];
            for (var k in o2) if (Object.prototype.hasOwnProperty.call(o2, k)) ar[ar.length] = k;
            return ar;
          };
          return ownKeys(o);
        };
        return function(mod) {
          if (mod && mod.__esModule) return mod;
          var result = {};
          if (mod != null) {
            for (var k = ownKeys(mod), i2 = 0; i2 < k.length; i2++) if (k[i2] !== "default") __createBinding(result, mod, k[i2]);
          }
          __setModuleDefault(result, mod);
          return result;
        };
      })();
      var _a;
      var _b;
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.FIELDS = void 0;
      exports.default = tokenize;
      var t = __importStar(require_tokenTypes());
      var unescapable = (_a = {}, _a[t.tab] = true, _a[t.newline] = true, _a[t.cr] = true, _a[t.feed] = true, _a);
      var wordDelimiters = (_b = {}, _b[t.space] = true, _b[t.tab] = true, _b[t.newline] = true, _b[t.cr] = true, _b[t.feed] = true, _b[t.ampersand] = true, _b[t.asterisk] = true, _b[t.bang] = true, _b[t.comma] = true, _b[t.colon] = true, _b[t.semicolon] = true, _b[t.openParenthesis] = true, _b[t.closeParenthesis] = true, _b[t.openSquare] = true, _b[t.closeSquare] = true, _b[t.singleQuote] = true, _b[t.doubleQuote] = true, _b[t.plus] = true, _b[t.pipe] = true, _b[t.tilde] = true, _b[t.greaterThan] = true, _b[t.equals] = true, _b[t.dollar] = true, _b[t.caret] = true, _b[t.slash] = true, _b);
      var hex = {};
      var hexChars = "0123456789abcdefABCDEF";
      for (i = 0; i < hexChars.length; i++) {
        hex[hexChars.charCodeAt(i)] = true;
      }
      var i;
      function consumeWord(css, start) {
        var next = start;
        var code;
        do {
          code = css.charCodeAt(next);
          if (wordDelimiters[code]) {
            return next - 1;
          } else if (code === t.backslash) {
            next = consumeEscape(css, next) + 1;
          } else {
            next++;
          }
        } while (next < css.length);
        return next - 1;
      }
      function consumeEscape(css, start) {
        var next = start;
        var code = css.charCodeAt(next + 1);
        if (unescapable[code]) {
        } else if (hex[code]) {
          var hexDigits = 0;
          do {
            next++;
            hexDigits++;
            code = css.charCodeAt(next + 1);
          } while (hex[code] && hexDigits < 6);
          if (hexDigits < 6 && code === t.space) {
            next++;
          }
        } else {
          next++;
        }
        return next;
      }
      exports.FIELDS = {
        TYPE: 0,
        START_LINE: 1,
        START_COL: 2,
        END_LINE: 3,
        END_COL: 4,
        START_POS: 5,
        END_POS: 6
      };
      function tokenize(input) {
        var tokens = [];
        var css = input.css.valueOf();
        var length = css.length;
        var offset = -1;
        var line = 1;
        var start = 0;
        var end = 0;
        var code, content, endColumn, endLine, escaped, escapePos, last, lines, next, nextLine, nextOffset, quote, tokenType;
        function unclosed(what, fix) {
          if (input.safe) {
            css += fix;
            next = css.length - 1;
          } else {
            throw input.error("Unclosed " + what, line, start - offset, start);
          }
        }
        while (start < length) {
          code = css.charCodeAt(start);
          if (code === t.newline) {
            offset = start;
            line += 1;
          }
          switch (code) {
            case t.space:
            case t.tab:
            case t.newline:
            case t.cr:
            case t.feed:
              next = start;
              do {
                next += 1;
                code = css.charCodeAt(next);
                if (code === t.newline) {
                  offset = next;
                  line += 1;
                }
              } while (code === t.space || code === t.newline || code === t.tab || code === t.cr || code === t.feed);
              tokenType = t.space;
              endLine = line;
              endColumn = next - offset - 1;
              end = next;
              break;
            case t.plus:
            case t.greaterThan:
            case t.tilde:
            case t.pipe:
              next = start;
              do {
                next += 1;
                code = css.charCodeAt(next);
              } while (code === t.plus || code === t.greaterThan || code === t.tilde || code === t.pipe);
              tokenType = t.combinator;
              endLine = line;
              endColumn = start - offset;
              end = next;
              break;
            // Consume these characters as single tokens.
            case t.asterisk:
            case t.ampersand:
            case t.bang:
            case t.comma:
            case t.equals:
            case t.dollar:
            case t.caret:
            case t.openSquare:
            case t.closeSquare:
            case t.colon:
            case t.semicolon:
            case t.openParenthesis:
            case t.closeParenthesis:
              next = start;
              tokenType = code;
              endLine = line;
              endColumn = start - offset;
              end = next + 1;
              break;
            case t.singleQuote:
            case t.doubleQuote:
              quote = code === t.singleQuote ? "'" : '"';
              next = start;
              do {
                escaped = false;
                next = css.indexOf(quote, next + 1);
                if (next === -1) {
                  unclosed("quote", quote);
                }
                escapePos = next;
                while (css.charCodeAt(escapePos - 1) === t.backslash) {
                  escapePos -= 1;
                  escaped = !escaped;
                }
              } while (escaped);
              tokenType = t.str;
              endLine = line;
              endColumn = start - offset;
              end = next + 1;
              break;
            default:
              if (code === t.slash && css.charCodeAt(start + 1) === t.asterisk) {
                next = css.indexOf("*/", start + 2) + 1;
                if (next === 0) {
                  unclosed("comment", "*/");
                }
                content = css.slice(start, next + 1);
                lines = content.split("\n");
                last = lines.length - 1;
                if (last > 0) {
                  nextLine = line + last;
                  nextOffset = next - lines[last].length;
                } else {
                  nextLine = line;
                  nextOffset = offset;
                }
                tokenType = t.comment;
                line = nextLine;
                endLine = nextLine;
                endColumn = next - nextOffset;
              } else if (code === t.slash) {
                next = start;
                tokenType = code;
                endLine = line;
                endColumn = start - offset;
                end = next + 1;
              } else {
                next = consumeWord(css, start);
                tokenType = t.word;
                endLine = line;
                endColumn = next - offset;
              }
              end = next + 1;
              break;
          }
          tokens.push([
            tokenType,
            // [0] Token type
            line,
            // [1] Starting line
            start - offset,
            // [2] Starting column
            endLine,
            // [3] Ending line
            endColumn,
            // [4] Ending column
            start,
            // [5] Start position / Source index
            end
            // [6] End position
          ]);
          if (nextOffset) {
            offset = nextOffset;
            nextOffset = null;
          }
          start = end;
        }
        return tokens;
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/parser.js
  var require_parser2 = __commonJS({
    "node_modules/postcss-selector-parser/dist/parser.js"(exports) {
      "use strict";
      var __assign = exports && exports.__assign || function() {
        __assign = Object.assign || function(t) {
          for (var s, i = 1, n = arguments.length; i < n; i++) {
            s = arguments[i];
            for (var p in s) if (Object.prototype.hasOwnProperty.call(s, p))
              t[p] = s[p];
          }
          return t;
        };
        return __assign.apply(this, arguments);
      };
      var __createBinding = exports && exports.__createBinding || (Object.create ? (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        var desc = Object.getOwnPropertyDescriptor(m, k);
        if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
          desc = { enumerable: true, get: function() {
            return m[k];
          } };
        }
        Object.defineProperty(o, k2, desc);
      }) : (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        o[k2] = m[k];
      }));
      var __setModuleDefault = exports && exports.__setModuleDefault || (Object.create ? (function(o, v) {
        Object.defineProperty(o, "default", { enumerable: true, value: v });
      }) : function(o, v) {
        o["default"] = v;
      });
      var __importStar = exports && exports.__importStar || /* @__PURE__ */ (function() {
        var ownKeys = function(o) {
          ownKeys = Object.getOwnPropertyNames || function(o2) {
            var ar = [];
            for (var k in o2) if (Object.prototype.hasOwnProperty.call(o2, k)) ar[ar.length] = k;
            return ar;
          };
          return ownKeys(o);
        };
        return function(mod) {
          if (mod && mod.__esModule) return mod;
          var result = {};
          if (mod != null) {
            for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
          }
          __setModuleDefault(result, mod);
          return result;
        };
      })();
      var __read = exports && exports.__read || function(o, n) {
        var m = typeof Symbol === "function" && o[Symbol.iterator];
        if (!m) return o;
        var i = m.call(o), r, ar = [], e;
        try {
          while ((n === void 0 || n-- > 0) && !(r = i.next()).done) ar.push(r.value);
        } catch (error) {
          e = { error };
        } finally {
          try {
            if (r && !r.done && (m = i["return"])) m.call(i);
          } finally {
            if (e) throw e.error;
          }
        }
        return ar;
      };
      var __spreadArray = exports && exports.__spreadArray || function(to, from, pack) {
        if (pack || arguments.length === 2) for (var i = 0, l = from.length, ar; i < l; i++) {
          if (ar || !(i in from)) {
            if (!ar) ar = Array.prototype.slice.call(from, 0, i);
            ar[i] = from[i];
          }
        }
        return to.concat(ar || Array.prototype.slice.call(from));
      };
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      var _a;
      var _b;
      Object.defineProperty(exports, "__esModule", { value: true });
      var root_1 = __importDefault(require_root2());
      var selector_1 = __importDefault(require_selector());
      var className_1 = __importDefault(require_className());
      var comment_1 = __importDefault(require_comment3());
      var id_1 = __importDefault(require_id());
      var tag_1 = __importDefault(require_tag());
      var string_1 = __importDefault(require_string());
      var pseudo_1 = __importDefault(require_pseudo());
      var attribute_1 = __importStar(require_attribute());
      var universal_1 = __importDefault(require_universal());
      var combinator_1 = __importDefault(require_combinator());
      var nesting_1 = __importDefault(require_nesting());
      var sortAscending_1 = __importDefault(require_sortAscending());
      var tokenize_1 = __importStar(require_tokenize2());
      var tokens = __importStar(require_tokenTypes());
      var types = __importStar(require_types());
      var util_1 = require_util();
      var WHITESPACE_TOKENS = (_a = {}, _a[tokens.space] = true, _a[tokens.cr] = true, _a[tokens.feed] = true, _a[tokens.newline] = true, _a[tokens.tab] = true, _a);
      var WHITESPACE_EQUIV_TOKENS = __assign(__assign({}, WHITESPACE_TOKENS), (_b = {}, _b[tokens.comment] = true, _b));
      function tokenStart(token) {
        return {
          line: token[tokenize_1.FIELDS.START_LINE],
          column: token[tokenize_1.FIELDS.START_COL]
        };
      }
      function tokenEnd(token) {
        return {
          line: token[tokenize_1.FIELDS.END_LINE],
          column: token[tokenize_1.FIELDS.END_COL]
        };
      }
      function getSource(startLine, startColumn, endLine, endColumn) {
        return {
          start: {
            line: startLine,
            column: startColumn
          },
          end: {
            line: endLine,
            column: endColumn
          }
        };
      }
      function getTokenSource(token) {
        return getSource(token[tokenize_1.FIELDS.START_LINE], token[tokenize_1.FIELDS.START_COL], token[tokenize_1.FIELDS.END_LINE], token[tokenize_1.FIELDS.END_COL]);
      }
      function getTokenSourceSpan(startToken, endToken) {
        if (!startToken) {
          return void 0;
        }
        return getSource(startToken[tokenize_1.FIELDS.START_LINE], startToken[tokenize_1.FIELDS.START_COL], endToken[tokenize_1.FIELDS.END_LINE], endToken[tokenize_1.FIELDS.END_COL]);
      }
      function unescapeProp(node, prop) {
        var value = node[prop];
        if (typeof value !== "string") {
          return;
        }
        if (value.indexOf("\\") !== -1) {
          (0, util_1.ensureObject)(node, "raws");
          node[prop] = (0, util_1.unesc)(value);
          if (node.raws[prop] === void 0) {
            node.raws[prop] = value;
          }
        }
        return node;
      }
      function indexesOf(array, item) {
        var i = -1;
        var indexes = [];
        while ((i = array.indexOf(item, i + 1)) !== -1) {
          indexes.push(i);
        }
        return indexes;
      }
      function isEscaped(word, index) {
        var escapeStart = index;
        while (word[escapeStart - 1] === "\\") {
          escapeStart--;
        }
        return (index - escapeStart) % 2 === 1;
      }
      function insideInterpolation(text) {
        if (!text) {
          return false;
        }
        var open = text.lastIndexOf("{");
        if (open < 1 || text.indexOf("}", open) !== -1) {
          return false;
        }
        var prefix = text[open - 1];
        return prefix === "#" || prefix === "@";
      }
      function uniqs() {
        return Array.from(new Set(Array.prototype.concat.apply([], arguments)));
      }
      var Parser = (
        /** @class */
        (function() {
          function Parser2(rule, options) {
            if (options === void 0) {
              options = {};
            }
            this.rule = rule;
            this.options = Object.assign({ lossy: false, safe: false }, options);
            this.position = 0;
            this.nestingDepth = 0;
            this.maxNestingDepth = (0, util_1.resolveMaxNestingDepth)(this.options.maxNestingDepth);
            this.commentPrefixes = /* @__PURE__ */ new WeakMap();
            this.css = typeof this.rule === "string" ? this.rule : this.rule.selector;
            var maxInputLength = (0, util_1.resolveMaxInputLength)(this.options.maxInputLength);
            if (this.css && this.css.length > maxInputLength) {
              throw this._errorGenerator()("Cannot parse selector: its length of ".concat(this.css.length, " exceeds the maximum of ").concat(maxInputLength, "."));
            }
            this.tokens = (0, tokenize_1.default)({
              css: this.css,
              error: this._errorGenerator(),
              safe: this.options.safe
            });
            var rootSource = getTokenSourceSpan(this.tokens[0], this.tokens[this.tokens.length - 1]);
            this.root = new root_1.default({ source: rootSource });
            this.root.errorGenerator = this._errorGenerator();
            var selector = new selector_1.default({
              source: { start: { line: 1, column: 1 } },
              sourceIndex: 0
            });
            this.root.append(selector);
            this.current = selector;
            this.loop();
          }
          Parser2.prototype._errorGenerator = function() {
            var _this = this;
            return function(message, errorOptions) {
              if (typeof _this.rule === "string") {
                return new Error(message);
              }
              return _this.rule.error(message, errorOptions);
            };
          };
          Parser2.prototype.namespaceSeparatorFollows = function(attr, pos) {
            var next = pos;
            while (attr[next] && attr[next][tokenize_1.FIELDS.TYPE] === tokens.space) {
              next++;
            }
            if (!attr[next] || this.content(attr[next]) !== "|") {
              return false;
            }
            next++;
            if (attr[next] && attr[next][tokenize_1.FIELDS.TYPE] === tokens.equals) {
              return false;
            }
            while (attr[next] && attr[next][tokenize_1.FIELDS.TYPE] === tokens.space) {
              next++;
            }
            return Boolean(attr[next]);
          };
          Parser2.prototype.attribute = function() {
            var attr = [];
            var startingToken = this.currToken;
            this.position++;
            while (this.position < this.tokens.length && this.currToken[tokenize_1.FIELDS.TYPE] !== tokens.closeSquare) {
              attr.push(this.currToken);
              this.position++;
            }
            if (!this.currToken) {
              return this.expected("closing square bracket", startingToken[tokenize_1.FIELDS.START_POS]);
            }
            if (this.currToken[tokenize_1.FIELDS.TYPE] !== tokens.closeSquare) {
              return this.expected("closing square bracket", this.currToken[tokenize_1.FIELDS.START_POS]);
            }
            var len = attr.length;
            var node = {
              source: getSource(startingToken[1], startingToken[2], this.currToken[3], this.currToken[4]),
              sourceIndex: startingToken[tokenize_1.FIELDS.START_POS]
            };
            if (len === 1 && !~[tokens.word].indexOf(attr[0][tokenize_1.FIELDS.TYPE])) {
              return this.expected("attribute", attr[0][tokenize_1.FIELDS.START_POS]);
            }
            var pos = 0;
            var spaceBefore = "";
            var commentBefore = "";
            var lastAdded = null;
            var spaceAfterMeaningfulToken = false;
            var namespaceSpaces = null;
            while (pos < len) {
              var token = attr[pos];
              var content = this.content(token);
              var next = attr[pos + 1];
              switch (token[tokenize_1.FIELDS.TYPE]) {
                case tokens.space:
                  spaceAfterMeaningfulToken = true;
                  if (this.options.lossy) {
                    break;
                  }
                  if (namespaceSpaces !== null) {
                    namespaceSpaces += content;
                    break;
                  }
                  if (lastAdded === "namespace") {
                    (0, util_1.ensureObject)(node, "raws");
                    node.raws.namespace = (node.raws.namespace || node.namespace) + content;
                    break;
                  }
                  if (lastAdded) {
                    (0, util_1.ensureObject)(node, "spaces", lastAdded);
                    var prevContent = node.spaces[lastAdded].after || "";
                    node.spaces[lastAdded].after = prevContent + content;
                    var existingComment = (0, util_1.getProp)(node, "raws", "spaces", lastAdded, "after") || null;
                    if (existingComment) {
                      node.raws.spaces[lastAdded].after = existingComment + content;
                    }
                  } else {
                    spaceBefore = spaceBefore + content;
                    commentBefore = commentBefore + content;
                  }
                  break;
                case tokens.asterisk:
                  if (next && next[tokenize_1.FIELDS.TYPE] === tokens.equals) {
                    node.operator = content;
                    lastAdded = "operator";
                  } else if ((!node.namespace || lastAdded === "namespace" && !spaceAfterMeaningfulToken) && next) {
                    node.namespace = (node.namespace || "") + content;
                    var rawValue = (0, util_1.getProp)(node, "raws", "namespace") || null;
                    if (rawValue) {
                      node.raws.namespace += content;
                    }
                    if (spaceBefore) {
                      (0, util_1.ensureObject)(node, "spaces", "attribute");
                      node.spaces.attribute.before = spaceBefore;
                      spaceBefore = "";
                    }
                    if (commentBefore) {
                      (0, util_1.ensureObject)(node, "raws", "spaces", "attribute");
                      node.raws.spaces.attribute.before = commentBefore;
                      commentBefore = "";
                    }
                    lastAdded = "namespace";
                  }
                  spaceAfterMeaningfulToken = false;
                  break;
                case tokens.dollar:
                  if (lastAdded === "value") {
                    var oldRawValue = (0, util_1.getProp)(node, "raws", "value");
                    node.value += "$";
                    if (oldRawValue) {
                      node.raws.value = oldRawValue + "$";
                    }
                    break;
                  }
                  if (lastAdded === "attribute" && insideInterpolation(node.attribute) && !(next && next[tokenize_1.FIELDS.TYPE] === tokens.equals)) {
                    var oldRawAttribute = (0, util_1.getProp)(node, "raws", "attribute");
                    node.attribute = (node.attribute || "") + "$";
                    if (oldRawAttribute) {
                      node.raws.attribute = oldRawAttribute + "$";
                    }
                    lastAdded = "attribute";
                    spaceAfterMeaningfulToken = false;
                    break;
                  }
                // Falls through
                case tokens.caret:
                  if (next && next[tokenize_1.FIELDS.TYPE] === tokens.equals) {
                    node.operator = content;
                    lastAdded = "operator";
                  }
                  spaceAfterMeaningfulToken = false;
                  break;
                case tokens.combinator:
                  if (content === "~" && next && next[tokenize_1.FIELDS.TYPE] === tokens.equals) {
                    node.operator = content;
                    lastAdded = "operator";
                  }
                  if (content !== "|") {
                    spaceAfterMeaningfulToken = false;
                    break;
                  }
                  if (next && next[tokenize_1.FIELDS.TYPE] === tokens.equals) {
                    node.operator = content;
                    lastAdded = "operator";
                  } else if (!node.operator) {
                    if (!node.namespace && !node.attribute) {
                      node.namespace = true;
                    }
                    namespaceSpaces = "";
                  }
                  spaceAfterMeaningfulToken = false;
                  break;
                case tokens.word:
                  if (this.namespaceSeparatorFollows(attr, pos + 1) && !node.operator && !node.namespace) {
                    node.namespace = content;
                    lastAdded = "namespace";
                  } else if (!node.attribute || lastAdded === "attribute" && !spaceAfterMeaningfulToken) {
                    if (spaceBefore) {
                      (0, util_1.ensureObject)(node, "spaces", "attribute");
                      node.spaces.attribute.before = spaceBefore;
                      spaceBefore = "";
                    }
                    if (commentBefore) {
                      (0, util_1.ensureObject)(node, "raws", "spaces", "attribute");
                      node.raws.spaces.attribute.before = commentBefore;
                      commentBefore = "";
                    }
                    if (namespaceSpaces) {
                      (0, util_1.ensureObject)(node, "raws");
                      node.raws.attribute = namespaceSpaces + (node.raws.attribute || node.attribute || "");
                    }
                    namespaceSpaces = null;
                    node.attribute = (node.attribute || "") + content;
                    var rawValue = (0, util_1.getProp)(node, "raws", "attribute") || null;
                    if (rawValue) {
                      node.raws.attribute += content;
                    }
                    lastAdded = "attribute";
                  } else if (!node.value && node.value !== "" || lastAdded === "value" && !(spaceAfterMeaningfulToken || node.quoteMark)) {
                    var unescaped_1 = (0, util_1.unesc)(content);
                    var oldRawValue = (0, util_1.getProp)(node, "raws", "value") || "";
                    var oldValue = node.value || "";
                    node.value = oldValue + unescaped_1;
                    node.quoteMark = null;
                    if (unescaped_1 !== content || oldRawValue) {
                      (0, util_1.ensureObject)(node, "raws");
                      node.raws.value = (oldRawValue || oldValue) + content;
                    }
                    lastAdded = "value";
                  } else {
                    var insensitive = content === "i" || content === "I";
                    var sensitive = content === "s" || content === "S";
                    if ((node.value || node.value === "") && (node.quoteMark || spaceAfterMeaningfulToken)) {
                      node.insensitive = insensitive;
                      node.sensitive = sensitive;
                      if (sensitive) {
                        if (content === "S") {
                          (0, util_1.ensureObject)(node, "raws");
                          node.raws.sensitiveFlag = content;
                        }
                      } else if (!insensitive || content === "I") {
                        (0, util_1.ensureObject)(node, "raws");
                        node.raws.insensitiveFlag = content;
                      }
                      lastAdded = "insensitive";
                      if (spaceBefore) {
                        (0, util_1.ensureObject)(node, "spaces", "insensitive");
                        node.spaces.insensitive.before = spaceBefore;
                        spaceBefore = "";
                      }
                      if (commentBefore) {
                        (0, util_1.ensureObject)(node, "raws", "spaces", "insensitive");
                        node.raws.spaces.insensitive.before = commentBefore;
                        commentBefore = "";
                      }
                    } else if (node.value || node.value === "") {
                      lastAdded = "value";
                      node.value += content;
                      if (node.raws.value) {
                        node.raws.value += content;
                      }
                    }
                  }
                  spaceAfterMeaningfulToken = false;
                  break;
                case tokens.str:
                  if (!node.attribute || !node.operator) {
                    return this.error("Expected an attribute followed by an operator preceding the string.", {
                      index: token[tokenize_1.FIELDS.START_POS]
                    });
                  }
                  var _a2 = (0, attribute_1.unescapeValue)(content), unescaped = _a2.unescaped, quoteMark = _a2.quoteMark;
                  node.value = unescaped;
                  node.quoteMark = quoteMark;
                  lastAdded = "value";
                  (0, util_1.ensureObject)(node, "raws");
                  node.raws.value = content;
                  spaceAfterMeaningfulToken = false;
                  break;
                case tokens.equals:
                  if (!node.attribute) {
                    return this.expected("attribute", token[tokenize_1.FIELDS.START_POS], content);
                  }
                  if (node.value) {
                    return this.error('Unexpected "=" found; an operator was already defined.', {
                      index: token[tokenize_1.FIELDS.START_POS]
                    });
                  }
                  node.operator = node.operator ? node.operator + content : content;
                  lastAdded = "operator";
                  spaceAfterMeaningfulToken = false;
                  break;
                case tokens.comment:
                  if (lastAdded) {
                    if (spaceAfterMeaningfulToken || next && next[tokenize_1.FIELDS.TYPE] === tokens.space || lastAdded === "insensitive") {
                      var lastComment = (0, util_1.getProp)(node, "spaces", lastAdded, "after") || "";
                      var rawLastComment = (0, util_1.getProp)(node, "raws", "spaces", lastAdded, "after") || lastComment;
                      (0, util_1.ensureObject)(node, "raws", "spaces", lastAdded);
                      node.raws.spaces[lastAdded].after = rawLastComment + content;
                    } else {
                      var lastValue = node[lastAdded] || "";
                      var rawLastValue = (0, util_1.getProp)(node, "raws", lastAdded) || lastValue;
                      (0, util_1.ensureObject)(node, "raws");
                      node.raws[lastAdded] = rawLastValue + content;
                    }
                  } else {
                    commentBefore = commentBefore + content;
                  }
                  break;
                default:
                  return this.error('Unexpected "'.concat(content, '" found.'), { index: token[tokenize_1.FIELDS.START_POS] });
              }
              pos++;
            }
            if (!node.attribute) {
              return this.expected("attribute", startingToken[tokenize_1.FIELDS.START_POS]);
            }
            unescapeProp(node, "attribute");
            unescapeProp(node, "namespace");
            this.newNode(new attribute_1.default(node));
            this.position++;
          };
          Parser2.prototype.parseWhitespaceEquivalentTokens = function(stopPosition) {
            if (stopPosition < 0) {
              stopPosition = this.tokens.length;
            }
            var startPosition = this.position;
            var nodes = [];
            var space = "";
            var lastComment = void 0;
            do {
              if (WHITESPACE_TOKENS[this.currToken[tokenize_1.FIELDS.TYPE]]) {
                if (!this.options.lossy) {
                  space += this.content();
                }
              } else if (this.currToken[tokenize_1.FIELDS.TYPE] === tokens.comment) {
                var spaces = {};
                if (space) {
                  spaces.before = space;
                  space = "";
                }
                lastComment = new comment_1.default({
                  value: this.content(),
                  source: getTokenSource(this.currToken),
                  sourceIndex: this.currToken[tokenize_1.FIELDS.START_POS],
                  spaces
                });
                nodes.push(lastComment);
              }
            } while (++this.position < stopPosition);
            if (space) {
              if (lastComment) {
                lastComment.spaces.after = space;
              } else if (!this.options.lossy) {
                var firstToken = this.tokens[startPosition];
                var lastToken = this.tokens[this.position - 1];
                nodes.push(new string_1.default({
                  value: "",
                  source: getSource(firstToken[tokenize_1.FIELDS.START_LINE], firstToken[tokenize_1.FIELDS.START_COL], lastToken[tokenize_1.FIELDS.END_LINE], lastToken[tokenize_1.FIELDS.END_COL]),
                  sourceIndex: firstToken[tokenize_1.FIELDS.START_POS],
                  spaces: { before: space, after: "" }
                }));
              }
            }
            return nodes;
          };
          Parser2.prototype.convertWhitespaceNodesToSpace = function(nodes, requiredSpace) {
            var _this = this;
            if (requiredSpace === void 0) {
              requiredSpace = false;
            }
            var space = "";
            var rawSpace = "";
            nodes.forEach(function(n) {
              var spaceBefore = _this.lossySpace(n.spaces.before, requiredSpace);
              var rawSpaceBefore = _this.lossySpace(n.rawSpaceBefore, requiredSpace);
              space += spaceBefore + _this.lossySpace(n.spaces.after, requiredSpace && spaceBefore.length === 0);
              rawSpace += spaceBefore + n.value + _this.lossySpace(n.rawSpaceAfter, requiredSpace && rawSpaceBefore.length === 0);
            });
            if (rawSpace === space) {
              rawSpace = void 0;
            }
            var result = { space, rawSpace };
            return result;
          };
          Parser2.prototype.isNamedCombinator = function(position) {
            if (position === void 0) {
              position = this.position;
            }
            return this.tokens[position + 0] && this.tokens[position + 0][tokenize_1.FIELDS.TYPE] === tokens.slash && this.tokens[position + 1] && this.tokens[position + 1][tokenize_1.FIELDS.TYPE] === tokens.word && this.tokens[position + 2] && this.tokens[position + 2][tokenize_1.FIELDS.TYPE] === tokens.slash;
          };
          Parser2.prototype.namedCombinator = function() {
            if (this.isNamedCombinator()) {
              var nameRaw = this.content(this.tokens[this.position + 1]);
              var name = (0, util_1.unesc)(nameRaw).toLowerCase();
              var raws = {};
              if (name !== nameRaw) {
                raws.value = "/".concat(nameRaw, "/");
              }
              var node = new combinator_1.default({
                value: "/".concat(name, "/"),
                source: getSource(this.currToken[tokenize_1.FIELDS.START_LINE], this.currToken[tokenize_1.FIELDS.START_COL], this.tokens[this.position + 2][tokenize_1.FIELDS.END_LINE], this.tokens[this.position + 2][tokenize_1.FIELDS.END_COL]),
                sourceIndex: this.currToken[tokenize_1.FIELDS.START_POS],
                raws
              });
              this.position = this.position + 3;
              return node;
            } else {
              this.unexpected();
            }
          };
          Parser2.prototype.combinator = function() {
            var _this = this;
            if (this.content() === "|") {
              return this.namespace();
            }
            var nextSigTokenPos = this.locateNextMeaningfulToken(this.position);
            if (nextSigTokenPos < 0 || this.tokens[nextSigTokenPos][tokenize_1.FIELDS.TYPE] === tokens.comma || this.tokens[nextSigTokenPos][tokenize_1.FIELDS.TYPE] === tokens.closeParenthesis) {
              var nodes = this.parseWhitespaceEquivalentTokens(nextSigTokenPos);
              if (nodes.length > 0) {
                var last = this.current.last;
                if (last) {
                  var _a2 = this.convertWhitespaceNodesToSpace(nodes), space = _a2.space, rawSpace = _a2.rawSpace;
                  if (rawSpace !== void 0) {
                    last.rawSpaceAfter += rawSpace;
                  }
                  last.spaces.after += space;
                } else {
                  nodes.forEach(function(n) {
                    return _this.newNode(n);
                  });
                }
              }
              return;
            }
            var firstToken = this.currToken;
            var spaceOrDescendantSelectorNodes = void 0;
            if (nextSigTokenPos > this.position) {
              spaceOrDescendantSelectorNodes = this.parseWhitespaceEquivalentTokens(nextSigTokenPos);
            }
            var node;
            if (this.isNamedCombinator()) {
              node = this.namedCombinator();
            } else if (this.currToken[tokenize_1.FIELDS.TYPE] === tokens.combinator) {
              node = new combinator_1.default({
                value: this.content(),
                source: getTokenSource(this.currToken),
                sourceIndex: this.currToken[tokenize_1.FIELDS.START_POS]
              });
              this.position++;
            } else if (WHITESPACE_TOKENS[this.currToken[tokenize_1.FIELDS.TYPE]]) {
            } else if (!spaceOrDescendantSelectorNodes) {
              this.unexpected();
            }
            if (node) {
              if (spaceOrDescendantSelectorNodes) {
                var _b2 = this.convertWhitespaceNodesToSpace(spaceOrDescendantSelectorNodes), space = _b2.space, rawSpace = _b2.rawSpace;
                node.spaces.before = space;
                node.rawSpaceBefore = rawSpace;
              }
            } else {
              var _c = this.convertWhitespaceNodesToSpace(spaceOrDescendantSelectorNodes, true), space = _c.space, rawSpace = _c.rawSpace;
              if (!rawSpace) {
                rawSpace = space;
              }
              var spaces = {};
              var raws = { spaces: {} };
              if (space.endsWith(" ") && rawSpace.endsWith(" ")) {
                spaces.before = space.slice(0, space.length - 1);
                raws.spaces.before = rawSpace.slice(0, rawSpace.length - 1);
              } else if (space[0] === " " && rawSpace[0] === " ") {
                spaces.after = space.slice(1);
                raws.spaces.after = rawSpace.slice(1);
              } else {
                raws.value = rawSpace;
              }
              node = new combinator_1.default({
                value: " ",
                source: getTokenSourceSpan(firstToken, this.tokens[this.position - 1]),
                sourceIndex: firstToken[tokenize_1.FIELDS.START_POS],
                spaces,
                raws
              });
            }
            if (this.currToken && this.currToken[tokenize_1.FIELDS.TYPE] === tokens.space) {
              node.spaces.after = this.optionalSpace(this.content());
              this.position++;
            }
            return this.newNode(node);
          };
          Parser2.prototype.flushPendingSpaces = function() {
            if (!this.spaces) {
              return;
            }
            var last = this.current.last;
            if (last) {
              last.spaces.after += this.spaces;
              this.spaces = "";
              return;
            }
            var token = this.currToken || this.prevToken;
            this.newNode(new string_1.default({
              value: "",
              source: token ? getTokenSource(token) : void 0,
              sourceIndex: token ? token[tokenize_1.FIELDS.START_POS] : 0
            }));
          };
          Parser2.prototype.comma = function() {
            this.flushPendingSpaces();
            if (this.position === this.tokens.length - 1) {
              this.root.trailingComma = true;
              this.position++;
              return;
            }
            this.current._inferEndPosition();
            var selector = new selector_1.default({
              source: {
                start: tokenStart(this.tokens[this.position + 1])
              },
              sourceIndex: this.tokens[this.position + 1][tokenize_1.FIELDS.START_POS]
            });
            this.current.parent.append(selector);
            this.current = selector;
            this.position++;
          };
          Parser2.prototype.comment = function() {
            var current = this.currToken;
            this.newNode(new comment_1.default({
              value: this.content(),
              source: getTokenSource(current),
              sourceIndex: current[tokenize_1.FIELDS.START_POS]
            }));
            this.position++;
          };
          Parser2.prototype.error = function(message, opts) {
            throw this.root.error(message, opts);
          };
          Parser2.prototype.missingBackslash = function() {
            return this.error("Expected a backslash preceding the semicolon.", {
              index: this.currToken[tokenize_1.FIELDS.START_POS]
            });
          };
          Parser2.prototype.missingParenthesis = function() {
            return this.expected("opening parenthesis", this.currToken[tokenize_1.FIELDS.START_POS]);
          };
          Parser2.prototype.missingSquareBracket = function() {
            return this.expected("opening square bracket", this.currToken[tokenize_1.FIELDS.START_POS]);
          };
          Parser2.prototype.unexpected = function() {
            return this.error("Unexpected '".concat(this.content(), "'. Escaping special characters with \\ may help."), this.currToken[tokenize_1.FIELDS.START_POS]);
          };
          Parser2.prototype.unexpectedPipe = function() {
            return this.error("Unexpected '|'.", this.currToken[tokenize_1.FIELDS.START_POS]);
          };
          Parser2.prototype.namespace = function() {
            var prev = this.prevToken;
            var before = prev && (prev[tokenize_1.FIELDS.TYPE] === tokens.word || prev[tokenize_1.FIELDS.TYPE] === tokens.asterisk || prev[tokenize_1.FIELDS.TYPE] === tokens.ampersand) ? this.content(prev) : true;
            if (!this.nextToken) {
              return this.unexpectedPipe();
            }
            if (this.nextToken[tokenize_1.FIELDS.TYPE] === tokens.word) {
              this.position++;
              return this.word(before);
            } else if (this.nextToken[tokenize_1.FIELDS.TYPE] === tokens.asterisk) {
              this.position++;
              return this.universal(before);
            }
            this.unexpectedPipe();
          };
          Parser2.prototype.nesting = function() {
            if (this.nextToken) {
              var nextContent = this.content(this.nextToken);
              if (nextContent === "|") {
                this.position++;
                return;
              }
            }
            var current = this.currToken;
            this.newNode(new nesting_1.default({
              value: this.content(),
              source: getTokenSource(current),
              sourceIndex: current[tokenize_1.FIELDS.START_POS]
            }));
            this.position++;
          };
          Parser2.prototype.parentheses = function() {
            var last = this.current.last;
            var unbalanced = 1;
            var openingToken = this.currToken;
            this.position++;
            if (last && last.type === types.PSEUDO) {
              var selector = new selector_1.default({
                source: { start: tokenStart(this.tokens[this.position]) },
                sourceIndex: this.tokens[this.position][tokenize_1.FIELDS.START_POS]
              });
              var cache = this.current;
              last.append(selector);
              this.current = selector;
              this.nestingDepth++;
              try {
                if (this.nestingDepth > this.maxNestingDepth) {
                  this.error("Cannot parse selector: nesting depth exceeds the maximum of ".concat(this.maxNestingDepth, "."), { index: this.currToken[tokenize_1.FIELDS.START_POS] });
                }
                while (this.position < this.tokens.length && unbalanced) {
                  if (this.currToken[tokenize_1.FIELDS.TYPE] === tokens.openParenthesis) {
                    unbalanced++;
                  }
                  if (this.currToken[tokenize_1.FIELDS.TYPE] === tokens.closeParenthesis) {
                    unbalanced--;
                  }
                  if (unbalanced) {
                    this.parse();
                  } else {
                    this.flushPendingSpaces();
                    this.current.source.end = tokenEnd(this.currToken);
                    this.current.parent.source.end = tokenEnd(this.currToken);
                    this.position++;
                  }
                }
              } finally {
                this.nestingDepth--;
              }
              this.current = cache;
            } else {
              var parenStart = this.currToken;
              var parenValue = "(";
              var parenEnd = void 0;
              for (; ; ) {
                while (this.position < this.tokens.length && unbalanced) {
                  if (this.currToken[tokenize_1.FIELDS.TYPE] === tokens.openParenthesis) {
                    unbalanced++;
                  }
                  if (this.currToken[tokenize_1.FIELDS.TYPE] === tokens.closeParenthesis) {
                    unbalanced--;
                  }
                  parenEnd = this.currToken;
                  parenValue += this.parseParenthesisToken(this.currToken);
                  this.position++;
                }
                if (unbalanced || !last || !this.currToken || this.currToken[tokenize_1.FIELDS.TYPE] !== tokens.openParenthesis) {
                  break;
                }
                openingToken = this.currToken;
                parenValue += "(";
                unbalanced = 1;
                this.position++;
              }
              if (last) {
                last.appendToPropertyAndEscape("value", parenValue, parenValue);
              } else {
                this.newNode(new string_1.default({
                  value: parenValue,
                  source: getSource(parenStart[tokenize_1.FIELDS.START_LINE], parenStart[tokenize_1.FIELDS.START_COL], parenEnd[tokenize_1.FIELDS.END_LINE], parenEnd[tokenize_1.FIELDS.END_COL]),
                  sourceIndex: parenStart[tokenize_1.FIELDS.START_POS]
                }));
              }
            }
            if (unbalanced) {
              return this.expected("closing parenthesis", (this.currToken || openingToken)[tokenize_1.FIELDS.START_POS]);
            }
          };
          Parser2.prototype.pseudo = function() {
            var _this = this;
            var pseudoStr = "";
            var startingToken = this.currToken;
            while (this.currToken && this.currToken[tokenize_1.FIELDS.TYPE] === tokens.colon) {
              pseudoStr += this.content();
              this.position++;
            }
            if (!this.currToken) {
              return this.expected(["pseudo-class", "pseudo-element"], this.position - 1);
            }
            if (this.currToken[tokenize_1.FIELDS.TYPE] === tokens.word) {
              this.splitWord(false, function(first, length) {
                pseudoStr += first;
                _this.newNode(new pseudo_1.default({
                  value: pseudoStr,
                  source: getTokenSourceSpan(startingToken, _this.currToken),
                  sourceIndex: startingToken[tokenize_1.FIELDS.START_POS]
                }));
                if (length > 1 && _this.nextToken && _this.nextToken[tokenize_1.FIELDS.TYPE] === tokens.openParenthesis) {
                  _this.error("Misplaced parenthesis.", {
                    index: _this.nextToken[tokenize_1.FIELDS.START_POS]
                  });
                }
              });
            } else {
              return this.expected(["pseudo-class", "pseudo-element"], this.currToken[tokenize_1.FIELDS.START_POS]);
            }
          };
          Parser2.prototype.currentHasOnlyComments = function() {
            var nodes = this.current.nodes;
            var checked = this.commentPrefixes.get(this.current) || 0;
            while (checked < nodes.length && nodes[checked].type === types.COMMENT) {
              checked++;
            }
            this.commentPrefixes.set(this.current, checked);
            return checked === nodes.length;
          };
          Parser2.prototype.space = function() {
            var content = this.content();
            if (this.position === 0 || this.prevToken[tokenize_1.FIELDS.TYPE] === tokens.comma || this.prevToken[tokenize_1.FIELDS.TYPE] === tokens.openParenthesis || this.currentHasOnlyComments()) {
              this.spaces = this.optionalSpace(content);
              this.position++;
            } else if (this.position === this.tokens.length - 1 || this.nextToken[tokenize_1.FIELDS.TYPE] === tokens.comma || this.nextToken[tokenize_1.FIELDS.TYPE] === tokens.closeParenthesis) {
              this.current.last.spaces.after = this.optionalSpace(content);
              this.position++;
            } else {
              this.combinator();
            }
          };
          Parser2.prototype.string = function() {
            var current = this.currToken;
            this.newNode(new string_1.default({
              value: this.content(),
              source: getTokenSource(current),
              sourceIndex: current[tokenize_1.FIELDS.START_POS]
            }));
            this.position++;
          };
          Parser2.prototype.universal = function(namespace) {
            var nextToken = this.nextToken;
            if (nextToken && this.content(nextToken) === "|") {
              this.position++;
              return this.namespace();
            }
            var current = this.currToken;
            this.newNode(new universal_1.default({
              value: this.content(),
              source: getTokenSource(current),
              sourceIndex: current[tokenize_1.FIELDS.START_POS]
            }), namespace);
            this.position++;
          };
          Parser2.prototype.splitWord = function(namespace, firstCallback) {
            var _this = this;
            var nextToken = this.nextToken;
            var word = this.content();
            while (nextToken && ~[tokens.dollar, tokens.caret, tokens.equals, tokens.word].indexOf(nextToken[tokenize_1.FIELDS.TYPE])) {
              this.position++;
              var current = this.content();
              word += current;
              if (current.lastIndexOf("\\") === current.length - 1) {
                var next = this.nextToken;
                if (next && next[tokenize_1.FIELDS.TYPE] === tokens.space) {
                  word += this.requiredSpace(this.content(next));
                  this.position++;
                }
              }
              nextToken = this.nextToken;
            }
            var isKeyframesPercent = /^\d+\.\d+%$/.test(word);
            var hasClass = isKeyframesPercent ? [] : indexesOf(word, ".").filter(function(i) {
              return !isEscaped(word, i);
            });
            var hasId = indexesOf(word, "#").filter(function(i) {
              return !isEscaped(word, i);
            });
            var interpolations = indexesOf(word, "#{");
            if (interpolations.length) {
              var interpolationIndexes_1 = new Set(interpolations);
              hasId = hasId.filter(function(hashIndex) {
                return !interpolationIndexes_1.has(hashIndex);
              });
            }
            var classIndexes = new Set(hasClass);
            var idIndexes = new Set(hasId);
            var indices = (0, sortAscending_1.default)(uniqs(__spreadArray(__spreadArray([0], __read(hasClass), false), __read(hasId), false)));
            indices.forEach(function(ind, i) {
              var index = indices[i + 1] || word.length;
              var value = word.slice(ind, index);
              if (i === 0 && firstCallback) {
                return firstCallback.call(_this, value, indices.length);
              }
              var node;
              var current2 = _this.currToken;
              var sourceIndex = current2[tokenize_1.FIELDS.START_POS] + indices[i];
              var source = getSource(current2[1], current2[2] + ind, current2[3], current2[2] + (index - 1));
              if (classIndexes.has(ind)) {
                var classNameOpts = {
                  value: value.slice(1),
                  source,
                  sourceIndex
                };
                node = new className_1.default(unescapeProp(classNameOpts, "value"));
              } else if (idIndexes.has(ind)) {
                var idOpts = {
                  value: value.slice(1),
                  source,
                  sourceIndex
                };
                node = new id_1.default(unescapeProp(idOpts, "value"));
              } else {
                var tagOpts = {
                  value,
                  source,
                  sourceIndex
                };
                unescapeProp(tagOpts, "value");
                node = new tag_1.default(tagOpts);
              }
              _this.newNode(node, namespace);
              namespace = null;
            });
            this.position++;
          };
          Parser2.prototype.word = function(namespace) {
            var nextToken = this.nextToken;
            if (nextToken && this.content(nextToken) === "|") {
              this.position++;
              return this.namespace();
            }
            return this.splitWord(namespace);
          };
          Parser2.prototype.loop = function() {
            while (this.position < this.tokens.length) {
              this.parse(true);
            }
            this.flushPendingSpaces();
            this.current._inferEndPosition();
            return this.root;
          };
          Parser2.prototype.parse = function(throwOnParenthesis) {
            switch (this.currToken[tokenize_1.FIELDS.TYPE]) {
              case tokens.space:
                this.space();
                break;
              case tokens.comment:
                this.comment();
                break;
              case tokens.openParenthesis:
                this.parentheses();
                break;
              case tokens.closeParenthesis:
                if (throwOnParenthesis) {
                  this.missingParenthesis();
                }
                break;
              case tokens.openSquare:
                this.attribute();
                break;
              case tokens.dollar:
              case tokens.caret:
              case tokens.equals:
              case tokens.word:
                this.word();
                break;
              case tokens.colon:
                this.pseudo();
                break;
              case tokens.comma:
                this.comma();
                break;
              case tokens.asterisk:
                this.universal();
                break;
              case tokens.ampersand:
                this.nesting();
                break;
              case tokens.slash:
              case tokens.combinator:
                this.combinator();
                break;
              case tokens.str:
                this.string();
                break;
              // These cases throw; no break needed.
              case tokens.closeSquare:
                this.missingSquareBracket();
              case tokens.semicolon:
                this.missingBackslash();
              default:
                this.unexpected();
            }
          };
          Parser2.prototype.expected = function(description, index, found) {
            if (Array.isArray(description)) {
              var last = description.pop();
              description = "".concat(description.join(", "), " or ").concat(last);
            }
            var an = /^[aeiou]/.test(description[0]) ? "an" : "a";
            if (!found) {
              return this.error("Expected ".concat(an, " ").concat(description, "."), { index });
            }
            return this.error("Expected ".concat(an, " ").concat(description, ', found "').concat(found, '" instead.'), { index });
          };
          Parser2.prototype.requiredSpace = function(space) {
            return this.options.lossy ? " " : space;
          };
          Parser2.prototype.optionalSpace = function(space) {
            return this.options.lossy ? "" : space;
          };
          Parser2.prototype.lossySpace = function(space, required) {
            if (this.options.lossy) {
              return required ? " " : "";
            } else {
              return space;
            }
          };
          Parser2.prototype.parseParenthesisToken = function(token) {
            var content = this.content(token);
            if (token[tokenize_1.FIELDS.TYPE] === tokens.space) {
              return this.requiredSpace(content);
            } else {
              return content;
            }
          };
          Parser2.prototype.newNode = function(node, namespace) {
            if (namespace) {
              if (/^ +$/.test(namespace)) {
                if (!this.options.lossy) {
                  this.spaces = (this.spaces || "") + namespace;
                }
                namespace = true;
              }
              node.namespace = namespace;
              unescapeProp(node, "namespace");
            }
            if (this.spaces) {
              node.spaces.before = this.spaces;
              this.spaces = "";
            }
            return this.current.append(node);
          };
          Parser2.prototype.content = function(token) {
            if (token === void 0) {
              token = this.currToken;
            }
            return this.css.slice(token[tokenize_1.FIELDS.START_POS], token[tokenize_1.FIELDS.END_POS]);
          };
          Object.defineProperty(Parser2.prototype, "currToken", {
            get: function() {
              return this.tokens[this.position];
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Parser2.prototype, "nextToken", {
            get: function() {
              return this.tokens[this.position + 1];
            },
            enumerable: false,
            configurable: true
          });
          Object.defineProperty(Parser2.prototype, "prevToken", {
            get: function() {
              return this.tokens[this.position - 1];
            },
            enumerable: false,
            configurable: true
          });
          Parser2.prototype.locateNextMeaningfulToken = function(startPosition) {
            if (startPosition === void 0) {
              startPosition = this.position + 1;
            }
            var searchPosition = startPosition;
            while (searchPosition < this.tokens.length) {
              if (WHITESPACE_EQUIV_TOKENS[this.tokens[searchPosition][tokenize_1.FIELDS.TYPE]]) {
                searchPosition++;
                continue;
              } else {
                return searchPosition;
              }
            }
            return -1;
          };
          return Parser2;
        })()
      );
      exports.default = Parser;
    }
  });

  // node_modules/postcss-selector-parser/dist/processor.js
  var require_processor2 = __commonJS({
    "node_modules/postcss-selector-parser/dist/processor.js"(exports) {
      "use strict";
      var __values = exports && exports.__values || function(o) {
        var s = typeof Symbol === "function" && Symbol.iterator, m = s && o[s], i = 0;
        if (m) return m.call(o);
        if (o && typeof o.length === "number") return {
          next: function() {
            if (o && i >= o.length) o = void 0;
            return { value: o && o[i++], done: !o };
          }
        };
        throw new TypeError(s ? "Object is not iterable." : "Symbol.iterator is not defined.");
      };
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      var parser_1 = __importDefault(require_parser2());
      var BOUND_METHODS = ["ast", "astSync", "transform", "transformSync", "process", "processSync"];
      var Processor = (
        /** @class */
        (function() {
          function Processor2(func, options) {
            var e_1, _a;
            this.func = func || function noop() {
            };
            this.funcRes = null;
            this.options = options;
            try {
              for (var BOUND_METHODS_1 = __values(BOUND_METHODS), BOUND_METHODS_1_1 = BOUND_METHODS_1.next(); !BOUND_METHODS_1_1.done; BOUND_METHODS_1_1 = BOUND_METHODS_1.next()) {
                var name = BOUND_METHODS_1_1.value;
                this[name] = this[name].bind(this);
              }
            } catch (e_1_1) {
              e_1 = { error: e_1_1 };
            } finally {
              try {
                if (BOUND_METHODS_1_1 && !BOUND_METHODS_1_1.done && (_a = BOUND_METHODS_1.return)) _a.call(BOUND_METHODS_1);
              } finally {
                if (e_1) throw e_1.error;
              }
            }
          }
          Processor2.prototype._shouldUpdateSelector = function(rule, options) {
            if (options === void 0) {
              options = {};
            }
            var merged = Object.assign({}, this.options, options);
            if (merged.updateSelector === false) {
              return false;
            } else {
              return typeof rule !== "string";
            }
          };
          Processor2.prototype._isLossy = function(options) {
            if (options === void 0) {
              options = {};
            }
            var merged = Object.assign({}, this.options, options);
            if (merged.lossless === false) {
              return true;
            } else {
              return false;
            }
          };
          Processor2.prototype._root = function(rule, options) {
            if (options === void 0) {
              options = {};
            }
            var parser = new parser_1.default(rule, this._parseOptions(options));
            return parser.root;
          };
          Processor2.prototype._parseOptions = function(options) {
            var merged = Object.assign({}, this.options, options);
            return {
              lossy: this._isLossy(merged),
              maxNestingDepth: merged.maxNestingDepth,
              maxInputLength: merged.maxInputLength
            };
          };
          Processor2.prototype._stringifyOptions = function(options) {
            var merged = Object.assign({}, this.options, options);
            return {
              maxNestingDepth: merged.maxNestingDepth
            };
          };
          Processor2.prototype._run = function(rule, options) {
            var _this = this;
            if (options === void 0) {
              options = {};
            }
            return new Promise(function(resolve, reject) {
              try {
                var root_1 = _this._root(rule, options);
                Promise.resolve(_this.func(root_1)).then(function(transform) {
                  var string = void 0;
                  if (_this._shouldUpdateSelector(rule, options)) {
                    string = root_1.toString(_this._stringifyOptions(options));
                    rule.selector = string;
                  }
                  return { transform, root: root_1, string };
                }).then(resolve, reject);
              } catch (e) {
                reject(e);
                return;
              }
            });
          };
          Processor2.prototype._runSync = function(rule, options) {
            if (options === void 0) {
              options = {};
            }
            var root = this._root(rule, options);
            var transform = this.func(root);
            if (transform && typeof transform.then === "function") {
              throw new Error("Selector processor returned a promise to a synchronous call.");
            }
            var string = void 0;
            if (options.updateSelector && typeof rule !== "string") {
              string = root.toString(this._stringifyOptions(options));
              rule.selector = string;
            }
            return { transform, root, string };
          };
          Processor2.prototype.ast = function(rule, options) {
            return this._run(rule, options).then(function(result) {
              return result.root;
            });
          };
          Processor2.prototype.astSync = function(rule, options) {
            return this._runSync(rule, options).root;
          };
          Processor2.prototype.transform = function(rule, options) {
            return this._run(rule, options).then(function(result) {
              return result.transform;
            });
          };
          Processor2.prototype.transformSync = function(rule, options) {
            return this._runSync(rule, options).transform;
          };
          Processor2.prototype.process = function(rule, options) {
            var _this = this;
            return this._run(rule, options).then(function(result) {
              return result.string || result.root.toString(_this._stringifyOptions(options));
            });
          };
          Processor2.prototype.processSync = function(rule, options) {
            var result = this._runSync(rule, options);
            return result.string || result.root.toString(this._stringifyOptions(options));
          };
          return Processor2;
        })()
      );
      exports.default = Processor;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/constructors.js
  var require_constructors = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/constructors.js"(exports) {
      "use strict";
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.universal = exports.tag = exports.string = exports.selector = exports.root = exports.pseudo = exports.nesting = exports.id = exports.comment = exports.combinator = exports.className = exports.attribute = void 0;
      var attribute_1 = __importDefault(require_attribute());
      var className_1 = __importDefault(require_className());
      var combinator_1 = __importDefault(require_combinator());
      var comment_1 = __importDefault(require_comment3());
      var id_1 = __importDefault(require_id());
      var nesting_1 = __importDefault(require_nesting());
      var pseudo_1 = __importDefault(require_pseudo());
      var root_1 = __importDefault(require_root2());
      var selector_1 = __importDefault(require_selector());
      var string_1 = __importDefault(require_string());
      var tag_1 = __importDefault(require_tag());
      var universal_1 = __importDefault(require_universal());
      var attribute = function(opts) {
        return new attribute_1.default(opts);
      };
      exports.attribute = attribute;
      var className = function(opts) {
        return new className_1.default(opts);
      };
      exports.className = className;
      var combinator = function(opts) {
        return new combinator_1.default(opts);
      };
      exports.combinator = combinator;
      var comment = function(opts) {
        return new comment_1.default(opts);
      };
      exports.comment = comment;
      var id = function(opts) {
        return new id_1.default(opts);
      };
      exports.id = id;
      var nesting = function(opts) {
        return new nesting_1.default(opts);
      };
      exports.nesting = nesting;
      var pseudo = function(opts) {
        return new pseudo_1.default(opts);
      };
      exports.pseudo = pseudo;
      var root = function(opts) {
        return new root_1.default(opts);
      };
      exports.root = root;
      var selector = function(opts) {
        return new selector_1.default(opts);
      };
      exports.selector = selector;
      var string = function(opts) {
        return new string_1.default(opts);
      };
      exports.string = string;
      var tag = function(opts) {
        return new tag_1.default(opts);
      };
      exports.tag = tag;
      var universal = function(opts) {
        return new universal_1.default(opts);
      };
      exports.universal = universal;
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/guards.js
  var require_guards = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/guards.js"(exports) {
      "use strict";
      var _a;
      Object.defineProperty(exports, "__esModule", { value: true });
      exports.isUniversal = exports.isTag = exports.isString = exports.isSelector = exports.isRoot = exports.isPseudo = exports.isNesting = exports.isIdentifier = exports.isComment = exports.isCombinator = exports.isClassName = exports.isAttribute = void 0;
      exports.isNode = isNode;
      exports.isPseudoElement = isPseudoElement;
      exports.isPseudoClass = isPseudoClass;
      exports.isContainer = isContainer;
      exports.isNamespace = isNamespace;
      var types_1 = require_types();
      var IS_TYPE = (_a = {}, _a[types_1.ATTRIBUTE] = true, _a[types_1.CLASS] = true, _a[types_1.COMBINATOR] = true, _a[types_1.COMMENT] = true, _a[types_1.ID] = true, _a[types_1.NESTING] = true, _a[types_1.PSEUDO] = true, _a[types_1.ROOT] = true, _a[types_1.SELECTOR] = true, _a[types_1.STRING] = true, _a[types_1.TAG] = true, _a[types_1.UNIVERSAL] = true, _a);
      function isNode(node) {
        return typeof node === "object" && IS_TYPE[node.type];
      }
      function isNodeType(type, node) {
        return isNode(node) && node.type === type;
      }
      exports.isAttribute = isNodeType.bind(null, types_1.ATTRIBUTE);
      exports.isClassName = isNodeType.bind(null, types_1.CLASS);
      exports.isCombinator = isNodeType.bind(null, types_1.COMBINATOR);
      exports.isComment = isNodeType.bind(null, types_1.COMMENT);
      exports.isIdentifier = isNodeType.bind(null, types_1.ID);
      exports.isNesting = isNodeType.bind(null, types_1.NESTING);
      exports.isPseudo = isNodeType.bind(null, types_1.PSEUDO);
      exports.isRoot = isNodeType.bind(null, types_1.ROOT);
      exports.isSelector = isNodeType.bind(null, types_1.SELECTOR);
      exports.isString = isNodeType.bind(null, types_1.STRING);
      exports.isTag = isNodeType.bind(null, types_1.TAG);
      exports.isUniversal = isNodeType.bind(null, types_1.UNIVERSAL);
      function isPseudoElement(node) {
        return (0, exports.isPseudo)(node) && node.value && (node.value.startsWith("::") || node.value.toLowerCase() === ":before" || node.value.toLowerCase() === ":after" || node.value.toLowerCase() === ":first-letter" || node.value.toLowerCase() === ":first-line");
      }
      function isPseudoClass(node) {
        return (0, exports.isPseudo)(node) && !isPseudoElement(node);
      }
      function isContainer(node) {
        return !!(isNode(node) && node.walk);
      }
      function isNamespace(node) {
        return (0, exports.isAttribute)(node) || (0, exports.isTag)(node);
      }
    }
  });

  // node_modules/postcss-selector-parser/dist/selectors/index.js
  var require_selectors = __commonJS({
    "node_modules/postcss-selector-parser/dist/selectors/index.js"(exports) {
      "use strict";
      var __createBinding = exports && exports.__createBinding || (Object.create ? (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        var desc = Object.getOwnPropertyDescriptor(m, k);
        if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
          desc = { enumerable: true, get: function() {
            return m[k];
          } };
        }
        Object.defineProperty(o, k2, desc);
      }) : (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        o[k2] = m[k];
      }));
      var __exportStar = exports && exports.__exportStar || function(m, exports2) {
        for (var p in m) if (p !== "default" && !Object.prototype.hasOwnProperty.call(exports2, p)) __createBinding(exports2, m, p);
      };
      Object.defineProperty(exports, "__esModule", { value: true });
      __exportStar(require_types(), exports);
      __exportStar(require_constructors(), exports);
      __exportStar(require_guards(), exports);
    }
  });

  // node_modules/postcss-selector-parser/dist/index.js
  var require_dist = __commonJS({
    "node_modules/postcss-selector-parser/dist/index.js"(exports, module) {
      "use strict";
      var __createBinding = exports && exports.__createBinding || (Object.create ? (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        var desc = Object.getOwnPropertyDescriptor(m, k);
        if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
          desc = { enumerable: true, get: function() {
            return m[k];
          } };
        }
        Object.defineProperty(o, k2, desc);
      }) : (function(o, m, k, k2) {
        if (k2 === void 0) k2 = k;
        o[k2] = m[k];
      }));
      var __setModuleDefault = exports && exports.__setModuleDefault || (Object.create ? (function(o, v) {
        Object.defineProperty(o, "default", { enumerable: true, value: v });
      }) : function(o, v) {
        o["default"] = v;
      });
      var __importStar = exports && exports.__importStar || /* @__PURE__ */ (function() {
        var ownKeys = function(o) {
          ownKeys = Object.getOwnPropertyNames || function(o2) {
            var ar = [];
            for (var k in o2) if (Object.prototype.hasOwnProperty.call(o2, k)) ar[ar.length] = k;
            return ar;
          };
          return ownKeys(o);
        };
        return function(mod) {
          if (mod && mod.__esModule) return mod;
          var result = {};
          if (mod != null) {
            for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
          }
          __setModuleDefault(result, mod);
          return result;
        };
      })();
      var __importDefault = exports && exports.__importDefault || function(mod) {
        return mod && mod.__esModule ? mod : { "default": mod };
      };
      var processor_1 = __importDefault(require_processor2());
      var selectors = __importStar(require_selectors());
      var parser = function(processor, options) {
        return new processor_1.default(processor, options);
      };
      Object.assign(parser, selectors);
      delete parser.__esModule;
      module.exports = parser;
    }
  });

  // node_modules/@csstools/selector-specificity/dist/index.cjs
  var require_dist2 = __commonJS({
    "node_modules/@csstools/selector-specificity/dist/index.cjs"(exports) {
      "use strict";
      var e = require_dist();
      function compare(e2, t) {
        return e2.a === t.a ? e2.b === t.b ? e2.c - t.c : e2.b - t.b : e2.a - t.a;
      }
      function selectorSpecificity(t, s) {
        const i = s?.customSpecificity?.(t);
        if (i) return i;
        if (!t) return { a: 0, b: 0, c: 0 };
        let c = 0, n = 0, o = 0;
        if ("universal" == t.type) return { a: 0, b: 0, c: 0 };
        if ("id" === t.type) c += 1;
        else if ("tag" === t.type) o += 1;
        else if ("class" === t.type) n += 1;
        else if ("attribute" === t.type) n += 1;
        else if (isPseudoElement(t)) switch (t.value.toLowerCase()) {
          case "::slotted":
            if (o += 1, t.nodes && t.nodes.length > 0) {
              const e2 = specificityOfMostSpecificListItem(t.nodes, s);
              c += e2.a, n += e2.b, o += e2.c;
            }
            break;
          case "::view-transition-group":
          case "::view-transition-image-pair":
          case "::view-transition-old":
          case "::view-transition-new":
            return t.nodes && 1 === t.nodes.length && "selector" === t.nodes[0].type && selectorNodeContainsNothingOrOnlyUniversal(t.nodes[0]) ? { a: 0, b: 0, c: 0 } : { a: 0, b: 0, c: 1 };
          default:
            o += 1;
        }
        else if (e.isPseudoClass(t)) switch (t.value.toLowerCase()) {
          case ":-webkit-any":
          case ":any":
          default:
            n += 1;
            break;
          case ":-moz-any":
          case ":has":
          case ":is":
          case ":matches":
          case ":not":
            if (t.nodes && t.nodes.length > 0) {
              const e2 = specificityOfMostSpecificListItem(t.nodes, s);
              c += e2.a, n += e2.b, o += e2.c;
            }
            break;
          case ":where":
            break;
          case ":nth-child":
          case ":nth-last-child":
            if (n += 1, t.nodes && t.nodes.length > 0) {
              const i2 = t.nodes[0].nodes.findIndex(((e2) => "tag" === e2.type && "of" === e2.value.toLowerCase()));
              if (i2 > -1) {
                const a = e.selector({ nodes: [], value: "" });
                t.nodes[0].nodes.slice(i2 + 1).forEach(((e2) => {
                  a.append(e2.clone());
                }));
                const r = [a];
                t.nodes.length > 1 && r.push(...t.nodes.slice(1));
                const l = specificityOfMostSpecificListItem(r, s);
                c += l.a, n += l.b, o += l.c;
              }
            }
            break;
          case ":local":
          case ":global":
            t.nodes && t.nodes.length > 0 && t.nodes.forEach(((e2) => {
              const t2 = selectorSpecificity(e2, s);
              c += t2.a, n += t2.b, o += t2.c;
            }));
            break;
          case ":host":
          case ":host-context":
            if (n += 1, t.nodes && t.nodes.length > 0) {
              const e2 = specificityOfMostSpecificListItem(t.nodes, s);
              c += e2.a, n += e2.b, o += e2.c;
            }
            break;
          case ":active-view-transition":
          case ":active-view-transition-type":
            return { a: 0, b: 1, c: 0 };
        }
        else e.isContainer(t) && t.nodes?.length > 0 && t.nodes.forEach(((e2) => {
          const t2 = selectorSpecificity(e2, s);
          c += t2.a, n += t2.b, o += t2.c;
        }));
        return { a: c, b: n, c: o };
      }
      function specificityOfMostSpecificListItem(e2, t) {
        let s = { a: 0, b: 0, c: 0 };
        return e2.forEach(((e3) => {
          const i = selectorSpecificity(e3, t);
          compare(i, s) < 0 || (s = i);
        })), s;
      }
      function isPseudoElement(t) {
        return e.isPseudoElement(t);
      }
      function selectorNodeContainsNothingOrOnlyUniversal(e2) {
        if (!e2) return false;
        if (!e2.nodes) return false;
        const t = e2.nodes.filter(((e3) => "comment" !== e3.type));
        return 0 === t.length || 1 === t.length && "universal" === t[0].type;
      }
      exports.compare = compare, exports.selectorSpecificity = selectorSpecificity, exports.specificityOfMostSpecificListItem = specificityOfMostSpecificListItem;
    }
  });

  // node_modules/@csstools/postcss-is-pseudo-class/dist/index.cjs
  var require_dist3 = __commonJS({
    "node_modules/@csstools/postcss-is-pseudo-class/dist/index.cjs"(exports, module) {
      "use strict";
      var e = require_dist();
      var s = require_dist2();
      function alwaysValidSelector(s2) {
        const o2 = e().astSync(s2);
        let n2 = true;
        return o2.walk(((e2) => {
          if ("class" !== e2.type && "comment" !== e2.type && "id" !== e2.type && "root" !== e2.type && "selector" !== e2.type && "string" !== e2.type && "tag" !== e2.type && "universal" !== e2.type && ("attribute" !== e2.type || e2.insensitive) && ("combinator" !== e2.type || "+" !== e2.value && ">" !== e2.value && "~" !== e2.value && " " !== e2.value) && ("pseudo" !== e2.type || e2.nodes?.length || ":hover" !== e2.value.toLowerCase() && ":focus" !== e2.value.toLowerCase())) {
            if ("pseudo" === e2.type && 1 === e2.nodes?.length && ":not" === e2.value.toLowerCase()) {
              let s3 = true;
              if (e2.nodes[0].walkCombinators((() => {
                s3 = false;
              })), s3) return;
            }
            return n2 = false, false;
          }
        })), n2;
      }
      function sortCompoundSelectorsInsideComplexSelector(s2) {
        if (!s2 || !s2.nodes || 1 === s2.nodes.length) return;
        const o2 = [];
        let n2 = [];
        for (let t2 = 0; t2 < s2.nodes.length; t2++) "combinator" !== s2.nodes[t2].type ? e.isPseudoElement(s2.nodes[t2]) ? (o2.push(n2), n2 = [s2.nodes[t2]]) : n2.push(s2.nodes[t2]) : (o2.push(n2), o2.push([s2.nodes[t2]]), n2 = []);
        o2.push(n2);
        const t = [];
        for (let e2 = 0; e2 < o2.length; e2++) {
          const s3 = o2[e2];
          s3.sort(((e3, s4) => "selector" === e3.type && "selector" === s4.type && e3.nodes.length && s4.nodes.length ? selectorTypeOrder(e3.nodes[0], e3.nodes[0].type) - selectorTypeOrder(s4.nodes[0], s4.nodes[0].type) : "selector" === e3.type && e3.nodes.length ? selectorTypeOrder(e3.nodes[0], e3.nodes[0].type) - selectorTypeOrder(s4, s4.type) : "selector" === s4.type && s4.nodes.length ? selectorTypeOrder(e3, e3.type) - selectorTypeOrder(s4.nodes[0], s4.nodes[0].type) : selectorTypeOrder(e3, e3.type) - selectorTypeOrder(s4, s4.type)));
          const n3 = new Set(s3.map(((e3) => e3.type))), r = n3.has("universal") && (n3.has("tag") || n3.has("attribute") || n3.has("class") || n3.has("id") || n3.has("pseudo"));
          for (let e3 = 0; e3 < s3.length; e3++) "universal" === s3[e3].type && r ? s3[e3].remove() : t.push(s3[e3]);
        }
        s2.removeAll();
        for (let o3 = t.length - 1; o3 >= 0; o3--) {
          const n3 = t[o3 - 1];
          if (t[o3].remove(), n3 && "tag" === n3.type && "tag" === t[o3].type) {
            const n4 = e.pseudo({ value: ":is", nodes: [e.selector({ value: "", nodes: [t[o3]] })] });
            n4.parent = s2, s2.nodes.unshift(n4);
          } else t[o3].parent = s2, s2.nodes.unshift(t[o3]);
        }
      }
      function selectorTypeOrder(s2, n2) {
        return e.isPseudoElement(s2) ? o.pseudoElement : o[n2];
      }
      var o = { universal: 0, tag: 1, pseudoElement: 2, id: 3, class: 4, attribute: 5, pseudo: 6, selector: 7, string: 8, root: 9, comment: 10 };
      function childAdjacentChild(e2) {
        return !(!e2 || !e2.nodes) && ("selector" === e2.type && (3 === e2.nodes.length && (!(!e2.nodes[0] || "pseudo" !== e2.nodes[0].type || ":-csstools-matches" !== e2.nodes[0].value) && (!(!e2.nodes[1] || "combinator" !== e2.nodes[1].type || "+" !== e2.nodes[1].value && "~" !== e2.nodes[1].value) && (!(!e2.nodes[2] || "pseudo" !== e2.nodes[2].type || ":-csstools-matches" !== e2.nodes[2].value) && (!(!e2.nodes[0].nodes || 1 !== e2.nodes[0].nodes.length) && ("selector" === e2.nodes[0].nodes[0].type && (!(!e2.nodes[0].nodes[0].nodes || 3 !== e2.nodes[0].nodes[0].nodes.length) && (!(!e2.nodes[0].nodes[0].nodes || "combinator" !== e2.nodes[0].nodes[0].nodes[1].type || ">" !== e2.nodes[0].nodes[0].nodes[1].value) && (!(!e2.nodes[2].nodes || 1 !== e2.nodes[2].nodes.length) && ("selector" === e2.nodes[2].nodes[0].type && (!(!e2.nodes[2].nodes[0].nodes || 3 !== e2.nodes[2].nodes[0].nodes.length) && (!(!e2.nodes[2].nodes[0].nodes || "combinator" !== e2.nodes[2].nodes[0].nodes[1].type || ">" !== e2.nodes[2].nodes[0].nodes[1].value) && (e2.nodes[0].nodes[0].insertAfter(e2.nodes[0].nodes[0].nodes[0], e2.nodes[2].nodes[0].nodes[0].clone()), e2.nodes[2].nodes[0].nodes[1].remove(), e2.nodes[2].nodes[0].nodes[0].remove(), e2.nodes[0].replaceWith(e2.nodes[0].nodes[0]), e2.nodes[2].replaceWith(e2.nodes[2].nodes[0]), true))))))))))))));
      }
      function isInCompoundWithOneOtherElement(s2) {
        if (!s2 || !s2.nodes) return false;
        if (!e.isSelector(s2)) return false;
        if (2 !== s2.nodes.length) return false;
        let o2 = -1, n2 = -1;
        s2.nodes[0] && e.isPseudoClass(s2.nodes[0]) && ":-csstools-matches" === s2.nodes[0].value ? (o2 = 0, n2 = 1) : s2.nodes[1] && e.isPseudoClass(s2.nodes[1]) && ":-csstools-matches" === s2.nodes[1].value && (o2 = 1, n2 = 0);
        const t = s2.nodes[o2];
        if (!t || !e.isPseudoClass(t) || 1 !== t.nodes.length) return false;
        const r = s2.nodes[n2];
        return !!r && (!e.isCombinator(r) && (!e.isPseudoElement(r) && (t.nodes[0].append(r.clone()), t.replaceWith(...t.nodes[0].nodes), r.remove(), true)));
      }
      function isPseudoInFirstCompound(s2) {
        if (!s2 || !s2.nodes) return false;
        if (!e.isSelector(s2)) return false;
        let o2 = -1;
        for (let n3 = 0; n3 < s2.nodes.length; n3++) {
          const t2 = s2.nodes[n3];
          if (e.isCombinator(t2)) return false;
          if (e.isPseudoElement(t2)) return false;
          if (e.isPseudoClass(t2)) {
            const e2 = t2;
            if (":-csstools-matches" === e2.value) {
              if (!e2.nodes || 1 !== e2.nodes.length) return false;
              o2 = n3;
              break;
            }
          }
        }
        if (-1 === o2) return false;
        const n2 = s2.nodes[o2];
        if (!n2 || !e.isPseudoClass(n2)) return false;
        const t = s2.nodes.slice(0, o2), r = s2.nodes.slice(o2 + 1);
        return t.forEach(((e2) => {
          n2.nodes[0].append(e2.clone());
        })), r.forEach(((e2) => {
          n2.nodes[0].append(e2.clone());
        })), n2.replaceWith(...n2.nodes), t.forEach(((e2) => {
          e2.remove();
        })), r.forEach(((e2) => {
          e2.remove();
        })), true;
      }
      function samePrecedingElement(s2) {
        if (!s2 || !s2.nodes) return false;
        if ("selector" !== s2.type) return false;
        let o2 = -1;
        for (let n3 = 0; n3 < s2.nodes.length; n3++) {
          const t2 = s2.nodes[n3];
          if (e.isCombinator(t2)) {
            o2 = n3;
            break;
          }
          if (e.isPseudoElement(t2)) return false;
        }
        if (-1 === o2) return false;
        const n2 = o2 + 1;
        if (!s2.nodes[o2] || "combinator" !== s2.nodes[o2].type || ">" !== s2.nodes[o2].value && "+" !== s2.nodes[o2].value) return false;
        const t = s2.nodes[o2].value;
        if (!s2.nodes[n2] || "pseudo" !== s2.nodes[n2].type || ":-csstools-matches" !== s2.nodes[n2].value) return false;
        if (!s2.nodes[n2].nodes || 1 !== s2.nodes[n2].nodes.length) return false;
        if ("selector" !== s2.nodes[n2].nodes[0].type) return false;
        if (!s2.nodes[n2].nodes[0].nodes || 3 !== s2.nodes[n2].nodes[0].nodes.length) return false;
        if (!s2.nodes[n2].nodes[0].nodes || "combinator" !== s2.nodes[n2].nodes[0].nodes[1].type || s2.nodes[n2].nodes[0].nodes[1].value !== t) return false;
        const r = s2.nodes[n2];
        if (!r || !e.isPseudoClass(r)) return false;
        const d = s2.nodes.slice(0, o2), l = s2.nodes.slice(n2 + 1);
        return s2.each(((e2) => {
          e2.remove();
        })), d.forEach(((e2) => {
          s2.append(e2);
        })), r.nodes[0].nodes.forEach(((e2) => {
          s2.append(e2);
        })), l.forEach(((e2) => {
          s2.append(e2);
        })), true;
      }
      function complexSelectors(s2, o2, n2, t) {
        return s2.flatMap(((s3) => {
          if (-1 === s3.indexOf(":-csstools-matches") && -1 === s3.toLowerCase().indexOf(":is")) return s3;
          const r = e().astSync(s3);
          return r.walkPseudos(((s4) => {
            if (":is" === s4.value.toLowerCase() && s4.nodes && s4.nodes.length && "selector" === s4.nodes[0].type && 0 === s4.nodes[0].nodes.length) return s4.value = ":not", void s4.nodes[0].append(e.universal());
            if (":-csstools-matches" === s4.value) if (!s4.nodes || s4.nodes.length) {
              if (s4.walkPseudos(((s5) => {
                if (e.isPseudoElement(s5)) {
                  let e2 = s5.value;
                  if (e2.startsWith("::-csstools-invalid-")) return;
                  for (; e2.startsWith(":"); ) e2 = e2.slice(1);
                  s5.value = `::-csstools-invalid-${e2}`, t();
                }
              })), 1 === s4.nodes.length && "selector" === s4.nodes[0].type) {
                if (1 === s4.nodes[0].nodes.length) return void s4.replaceWith(s4.nodes[0].nodes[0]);
                if (!s4.nodes[0].some(((e2) => "combinator" === e2.type))) return void s4.replaceWith(...s4.nodes[0].nodes);
              }
              1 !== r.nodes.length || "selector" !== r.nodes[0].type || 1 !== r.nodes[0].nodes.length || r.nodes[0].nodes[0] !== s4 ? childAdjacentChild(s4.parent) || isInCompoundWithOneOtherElement(s4.parent) || isPseudoInFirstCompound(s4.parent) || samePrecedingElement(s4.parent) || ("warning" === o2.onComplexSelector && n2(), s4.value = ":is") : s4.replaceWith(...s4.nodes[0].nodes);
            } else s4.remove();
          })), r.walk(((e2) => {
            "selector" === e2.type && "nodes" in e2 && 1 === e2.nodes.length && "selector" === e2.nodes[0].type && e2.replaceWith(e2.nodes[0]);
          })), r.walk(((e2) => {
            "nodes" in e2 && sortCompoundSelectorsInsideComplexSelector(e2);
          })), r.toString();
        })).filter(((e2) => !!e2));
      }
      function splitSelectors(o2, n2, t = 0) {
        const r = ":not(#" + n2.specificityMatchingName + ")", d = ":not(." + n2.specificityMatchingName + ")", l = ":not(" + n2.specificityMatchingName + ")";
        return o2.flatMap(((o3) => {
          if (-1 === o3.toLowerCase().indexOf(":is")) return o3;
          let i = false;
          const a = [];
          if (e().astSync(o3).walkPseudos(((e2) => {
            if (":is" !== e2.value.toLowerCase() || !e2.nodes || !e2.nodes.length) return;
            if ("selector" === e2.nodes[0].type && 0 === e2.nodes[0].nodes.length) return;
            if ("pseudo" === e2.parent?.parent?.type && ":not" === e2.parent?.parent?.value?.toLowerCase()) return void a.push([{ start: e2.parent.parent.sourceIndex, end: e2.parent.parent.sourceIndex + e2.parent.parent.toString().length, option: `:not(${e2.nodes.toString()})` }]);
            if ("pseudo" === e2.parent?.parent?.type && ":has" === e2.parent?.parent?.value?.toLowerCase()) return void (e2.value = ":-csstools-matches");
            let o4 = e2.parent;
            for (; o4; ) {
              if (o4.value && ":is" === o4.value.toLowerCase() && "pseudo" === o4.type) return void (i = true);
              o4 = o4.parent;
            }
            const n3 = s.selectorSpecificity(e2), t2 = e2.sourceIndex, c2 = t2 + e2.toString().length, u = [];
            e2.nodes.forEach(((e3) => {
              const o5 = { start: t2, end: c2, option: "" }, i2 = s.selectorSpecificity(e3);
              let a2 = e3.toString().trim();
              const p = Math.max(0, n3.a - i2.a), h = Math.max(0, n3.b - i2.b), f = Math.max(0, n3.c - i2.c);
              for (let e4 = 0; e4 < p; e4++) a2 += r;
              for (let e4 = 0; e4 < h; e4++) a2 += d;
              for (let e4 = 0; e4 < f; e4++) a2 += l;
              o5.option = a2, u.push(o5);
            })), a.push(u);
          })), !a.length) return [o3];
          let c = [];
          return cartesianProduct(...a).forEach(((e2) => {
            let s2 = "";
            for (let n3 = 0; n3 < e2.length; n3++) {
              const t2 = e2[n3];
              s2 += o3.substring(e2[n3 - 1]?.end || 0, e2[n3].start), s2 += ":-csstools-matches(" + t2.option + ")", n3 === e2.length - 1 && (s2 += o3.substring(e2[n3].end));
            }
            c.push(s2);
          })), i && t < 10 && (c = splitSelectors(c, n2, t + 1)), c;
        })).filter(((e2) => !!e2));
      }
      function cartesianProduct(...e2) {
        const s2 = [], o2 = e2.length - 1;
        return (function helper(n2, t) {
          for (let r = 0, d = e2[t].length; r < d; r++) {
            const d2 = n2.slice(0);
            d2.push(e2[t][r]), t === o2 ? s2.push(d2) : helper(d2, t + 1);
          }
        })([], 0), s2;
      }
      var n = /:is\(/i;
      var creator = (e2) => {
        const s2 = { specificityMatchingName: "does-not-exist", ...e2 || {} };
        return { postcssPlugin: "postcss-is-pseudo-class", prepare() {
          const e3 = /* @__PURE__ */ new WeakSet();
          return { postcssPlugin: "postcss-is-pseudo-class", Rule(o2, { result: t }) {
            if (!o2.selector) return;
            if (!n.test(o2.selector)) return;
            if (e3.has(o2)) return;
            let r = false;
            const warnOnComplexSelector = () => {
              "warning" === s2.onComplexSelector && (r || (r = true, o2.warn(t, `Complex selectors in '${o2.selector}' can not be transformed to an equivalent selector without ':is()'.`)));
            };
            let d = false;
            const warnOnPseudoElements = () => {
              "warning" === s2.onPseudoElement && (d || (d = true, o2.warn(t, `Pseudo elements are not allowed in ':is()', unable to transform '${o2.selector}'`)));
            };
            try {
              let n2 = false;
              const t2 = [], r2 = complexSelectors(splitSelectors(o2.selectors, { specificityMatchingName: s2.specificityMatchingName }), { onComplexSelector: s2.onComplexSelector }, warnOnComplexSelector, warnOnPseudoElements);
              if (Array.from(new Set(r2)).forEach(((s3) => {
                if (o2.selectors.indexOf(s3) > -1) t2.push(s3);
                else {
                  if (alwaysValidSelector(s3)) return t2.push(s3), void (n2 = true);
                  e3.add(o2), o2.cloneBefore({ selector: s3 }), n2 = true;
                }
              })), t2.length && n2 && (e3.add(o2), o2.cloneBefore({ selectors: t2 })), !s2.preserve) {
                if (!n2) return;
                o2.remove();
              }
            } catch (e4) {
              if (!(e4 instanceof Error)) throw e4;
              if (e4.message.indexOf("call stack size exceeded") > -1) throw e4;
              o2.warn(t, `Failed to parse selector "${o2.selector}" with error: ${e4.message}`);
            }
          } };
        } };
      };
      creator.postcss = true, module.exports = creator;
    }
  });

  // node_modules/@csstools/selector-resolve-nested/dist/index.cjs
  var require_dist4 = __commonJS({
    "node_modules/@csstools/selector-resolve-nested/dist/index.cjs"(exports) {
      "use strict";
      var e = require_dist();
      function sourceFrom(e2) {
        return { sourceIndex: e2.sourceIndex ?? 0, source: e2.source };
      }
      function sortCompoundSelectorsInsideComplexSelector(o2) {
        const t = [];
        let r = [];
        o2.each(((o3) => {
          if ("combinator" === o3.type) return t.push(r, [o3]), void (r = []);
          if (e.isPseudoElement(o3)) return t.push(r), void (r = [o3]);
          if ("universal" === o3.type && r.find(((e2) => "universal" === e2.type))) o3.remove();
          else {
            if ("tag" === o3.type && r.find(((e2) => "tag" === e2.type))) {
              o3.remove();
              const t2 = e.selector({ value: "", ...sourceFrom(o3) });
              t2.append(o3);
              const n2 = e.pseudo({ value: ":is", ...sourceFrom(o3) });
              return n2.append(t2), void r.push(n2);
            }
            r.push(o3);
          }
        })), t.push(r);
        const n = [];
        for (let e2 = 0; e2 < t.length; e2++) {
          const o3 = t[e2];
          o3.sort(((e3, o4) => selectorTypeOrder(e3) - selectorTypeOrder(o4))), n.push(...o3);
        }
        o2.removeAll();
        for (let e2 = n.length - 1; e2 >= 0; e2--) n[e2].remove(), n[e2].parent = o2, o2.nodes.unshift(n[e2]);
      }
      function selectorTypeOrder(t) {
        return e.isPseudoElement(t) ? o.pseudoElement : o[t.type];
      }
      var o = { universal: 0, tag: 1, pseudoElement: 2, nesting: 3, id: 4, class: 5, attribute: 6, pseudo: 7, comment: 8 };
      function prepareParentSelectors(o2, t = false) {
        if (t || !isCompoundSelector(o2.nodes)) {
          const t2 = e.pseudo({ value: ":is", ...sourceFrom(o2) });
          return o2.nodes.forEach(((e2) => {
            t2.append(e2.clone());
          })), [t2];
        }
        return o2.nodes[0].nodes.map(((e2) => e2.clone()));
      }
      function isCompoundSelector(o2) {
        return 1 === o2.length && !o2[0].nodes.some(((o3) => "combinator" === o3.type || e.isPseudoElement(o3)));
      }
      function combinationsWithSizeN(e2, o2) {
        if (o2 < 2) throw new Error("n must be greater than 1");
        if (e2.length < 2) throw new Error("s must be greater than 1");
        if (Math.pow(e2.length, o2) > 1e4) throw new Error("Too many combinations when trying to resolve a nested selector with lists, reduce the complexity of your selectors");
        const t = [];
        for (let e3 = 0; e3 < o2; e3++) t[e3] = 0;
        const r = [];
        for (; ; ) {
          const n = [];
          for (let s = o2 - 1; s >= 0; s--) {
            let o3 = t[s];
            if (o3 >= e2.length) {
              if (o3 = 0, t[s] = 0, 0 === s) return r;
              t[s - 1] += 1;
            }
            n[s] = e2[o3].clone();
          }
          r.push(n), t[t.length - 1]++;
        }
      }
      exports.flattenNestedSelector = function flattenNestedSelector(o2, t) {
        const r = [];
        for (let n2 = 0; n2 < o2.nodes.length; n2++) {
          const s = o2.nodes[n2].clone();
          let c, l = 0;
          {
            let o3 = false;
            s.walkNesting((() => {
              o3 = true, l++;
            })), o3 ? "combinator" === s.nodes[0]?.type && (s.prepend(e.nesting({ ...sourceFrom(s) })), l++) : (s.prepend(e.combinator({ value: " ", ...sourceFrom(s) })), s.prepend(e.nesting({ ...sourceFrom(s) })), l++);
          }
          let p = [];
          if (l > 1 && t.nodes.length > 1) p = combinationsWithSizeN(t.nodes, l), c = p.length;
          else {
            c = t.nodes.length;
            for (let e2 = 0; e2 < t.nodes.length; e2++) {
              p.push([]);
              for (let o3 = 0; o3 < l; o3++) p[e2].push(t.nodes[e2].clone());
            }
          }
          for (let e2 = 0; e2 < c; e2++) {
            let o3 = 0;
            const t2 = s.clone();
            t2.walkNesting(((t3) => {
              const r2 = p[e2][o3];
              o3++, t3.replaceWith(...r2.nodes);
            })), r.push(t2);
          }
        }
        const n = e.root({ value: "", ...sourceFrom(o2) });
        return r.forEach(((e2) => {
          n.append(e2);
        })), n;
      }, exports.resolveNestedSelector = function resolveNestedSelector(o2, t, r) {
        const n = [];
        for (let s2 = 0; s2 < o2.nodes.length; s2++) {
          const c = o2.nodes[s2].clone();
          if (!r?.ignoreImplicitNesting) {
            let o3 = false;
            c.walkNesting((() => (o3 = true, false))), o3 ? "combinator" === c.nodes[0]?.type && c.prepend(e.nesting({ ...sourceFrom(c) })) : (c.prepend(e.combinator({ value: " ", ...sourceFrom(c) })), c.prepend(e.nesting({ ...sourceFrom(c) })));
          }
          {
            const e2 = /* @__PURE__ */ new Set();
            c.walkNesting(((o3) => {
              const r2 = o3.parent;
              r2 && (e2.add(r2), "pseudo" === r2.parent?.type && ":has" === r2.parent.value?.toLowerCase() ? o3.replaceWith(...prepareParentSelectors(t, true)) : o3.replaceWith(...prepareParentSelectors(t)));
            }));
            for (const o3 of e2) sortCompoundSelectorsInsideComplexSelector(o3);
          }
          c.walk(((e2) => {
            "combinator" === e2.type && "" !== e2.value.trim() ? (e2.rawSpaceAfter = " ", e2.rawSpaceBefore = " ") : (e2.rawSpaceAfter = "", e2.rawSpaceBefore = "");
          })), n.push(c);
        }
        const s = e.root({ value: "", ...sourceFrom(o2) });
        return n.forEach(((e2) => {
          s.append(e2);
        })), s;
      };
    }
  });

  // node_modules/postcss-nesting/dist/index.cjs
  var require_dist5 = __commonJS({
    "node_modules/postcss-nesting/dist/index.cjs"(exports, module) {
      "use strict";
      var e = require_dist();
      var t = require_dist2();
      var n = require_dist4();
      var r = e.pseudo({ value: ":is" });
      function sortCompoundSelectorsInsideComplexSelector(t2) {
        if (!t2 || !t2.nodes) return;
        const n2 = [];
        let o2 = [];
        for (let s3 = 0; s3 < t2.nodes.length; s3++) if ("combinator" !== t2.nodes[s3].type) if (e.isPseudoElement(t2.nodes[s3])) n2.push(o2), o2 = [t2.nodes[s3]];
        else {
          if ("tag" === t2.nodes[s3].type && o2.find(((e2) => "tag" === e2.type))) {
            const n3 = r.clone({}), o3 = t2.nodes[s3];
            o3.replaceWith(n3), n3.append(e.selector({ nodes: [o3], value: void 0 }));
          }
          o2.push(t2.nodes[s3]);
        }
        else n2.push(o2), n2.push([t2.nodes[s3]]), o2 = [];
        n2.push(o2);
        const s2 = [];
        for (let e2 = 0; e2 < n2.length; e2++) {
          const t3 = n2[e2];
          t3.sort(((e3, t4) => "selector" === e3.type && "selector" === t4.type && e3.nodes.length && t4.nodes.length ? selectorTypeOrder(e3.nodes[0]) - selectorTypeOrder(t4.nodes[0]) : "selector" === e3.type && e3.nodes.length ? selectorTypeOrder(e3.nodes[0]) - selectorTypeOrder(t4) : "selector" === t4.type && t4.nodes.length ? selectorTypeOrder(e3) - selectorTypeOrder(t4.nodes[0]) : selectorTypeOrder(e3) - selectorTypeOrder(t4)));
          for (let e3 = 0; e3 < t3.length; e3++) s2.push(t3[e3]);
        }
        t2.removeAll();
        for (let e2 = s2.length - 1; e2 >= 0; e2--) s2[e2].remove(), s2[e2].parent = t2, t2.nodes.unshift(s2[e2]);
      }
      function selectorTypeOrder(t2) {
        return e.isPseudoElement(t2) ? o.pseudoElement : o[t2.type];
      }
      var o = { universal: 0, tag: 1, pseudoElement: 2, id: 3, class: 4, attribute: 5, pseudo: 6, selector: 7, string: 8, root: 9, comment: 10 };
      function isAtRule(e2) {
        return e2 && "atrule" === e2.type;
      }
      function isNestRule(e2) {
        return e2 && isAtRule(e2) && "nest" === e2.name;
      }
      function isRule(e2) {
        return e2 && "rule" === e2.type;
      }
      function ampersandToScope$1(t2, n2) {
        let r2, o2 = t2.parent;
        for (; o2; ) {
          if ("rule" === o2.type) return;
          if (isAtRule(o2) && "scope" === o2.name) return;
          o2 = o2.parent;
        }
        try {
          r2 = e().astSync(t2.selector);
        } catch (e2) {
          return void t2.warn(n2, `Failed to parse selector : "${t2.selector}" with message: "${e2 instanceof Error ? e2.message : e2}"`);
        }
        r2 && (r2.walkNesting(((t3) => {
          const n3 = t3.parent;
          t3.replaceWith(e.pseudo({ value: ":scope" })), n3 && sortCompoundSelectorsInsideComplexSelector(n3);
        })), t2.selector = r2.toString());
      }
      function cleanupParent(e2) {
        if (!e2.nodes.length) return void e2.remove();
        const t2 = e2.nodes.filter(((e3) => "comment" === e3.type));
        t2.length === e2.nodes.length && e2.replaceWith(...t2);
      }
      function groupDeclarations(e2) {
        const t2 = [], n2 = [];
        e2.each(((e3) => {
          if (isDeclarationLike(e3, n2.length > 0)) t2.push(e3);
          else {
            if ("comment" === e3.type) {
              let r2 = e3.next();
              for (; r2 && "comment" === r2.type; ) r2 = r2.next();
              if (isDeclarationLike(r2, n2.length > 0)) return void t2.push(e3);
            }
            n2.push(e3);
          }
        })), e2.removeAll(), t2.forEach(((t3) => {
          e2.append(t3);
        })), n2.forEach(((t3) => {
          e2.append(t3);
        }));
      }
      function isDeclarationLike(e2, t2) {
        return !!e2 && ("decl" === e2.type || "atrule" === e2.type && "mixin" === e2.name.toLowerCase() && !t2);
      }
      function comma(e2) {
        const t2 = [];
        let n2 = "", r2 = false, o2 = 0, s2 = false, i2 = false;
        for (const l of e2) i2 ? i2 = false : "\\" === l ? i2 = true : s2 ? l === s2 && (s2 = false) : '"' === l || "'" === l ? s2 = l : "(" === l ? o2 += 1 : ")" === l ? o2 > 0 && (o2 -= 1) : 0 === o2 && "," === l && (r2 = true), r2 ? ("" !== n2 && t2.push(n2.trim()), n2 = "", r2 = false) : n2 += l;
        return t2.push(n2.trim()), t2;
      }
      function shiftNodesBeforeParent(e2, t2) {
        const n2 = t2.index(e2);
        if (n2) {
          const e3 = t2.cloneBefore().removeAll().append(t2.nodes.slice(0, n2));
          e3.raws.semicolon = true, cleanupParent(e3);
        }
        t2.before(e2), t2.raws.semicolon = true;
      }
      var s = ["container", "document", "media", "supports", "layer", "starting-style"];
      function transformAtruleWithinAtrule(e2, t2) {
        var n2, r2;
        groupDeclarations(t2), shiftNodesBeforeParent(e2, t2), e2.params = (n2 = t2.params, r2 = e2.params, comma(n2).map(((e3) => comma(r2).map(((t3) => `${e3} and ${t3}`)).join(", "))).join(", ")), cleanupParent(t2);
      }
      function isAtruleWithinAtrule(e2, t2) {
        return s.includes(e2.name) && e2.name === t2.name;
      }
      function atruleWithinRule$1(e2, t2, n2, r2, o2) {
        if (groupDeclarations(t2), shiftNodesBeforeParent(e2, t2), e2.nodes) {
          const s2 = t2.clone().removeAll().append(e2.nodes);
          e2.append(s2), cleanupParent(t2), r2(s2, n2, o2);
        } else cleanupParent(t2);
      }
      function isAtruleWithinRule$1(e2) {
        return s.includes(e2.name);
      }
      function combinationsWithSizeN(e2, t2) {
        if (t2 < 2) throw new Error("n must be greater than 1");
        if (e2.length < 2) throw new Error("s must be greater than 1");
        if (Math.pow(e2.length, t2) > 1e4) throw new Error("Too many combinations when trying to resolve a nested selector with lists, reduce the complexity of your selectors");
        const n2 = [];
        for (let e3 = 0; e3 < t2; e3++) n2[e3] = 0;
        const r2 = [];
        for (; ; ) {
          const o2 = [];
          for (let s2 = t2 - 1; s2 >= 0; s2--) {
            let t3 = n2[s2];
            if (t3 >= e2.length) {
              if (t3 = 0, n2[s2] = 0, 0 === s2) return r2;
              n2[s2 - 1] += 1;
            }
            o2[s2] = e2[t3].clone();
          }
          r2.push(o2), n2[n2.length - 1]++;
        }
      }
      function nodesAreEquallySpecific(n2) {
        const r2 = n2.map(((t2) => e().astSync(t2))).map(((e2) => t.selectorSpecificity(e2))), o2 = r2[0];
        for (let e2 = 1; e2 < r2.length; e2++) if (o2.a !== r2[e2].a || o2.b !== r2[e2].b || o2.c !== r2[e2].c) return false;
        return true;
      }
      function mergeSelectors$1(t2, n2, r2) {
        let o2 = [];
        o2 = nodesAreEquallySpecific(t2) || r2.noIsPseudoSelector ? t2.map(((t3) => e().astSync(t3))) : [e().astSync(`:is(${t2.join(",")})`)];
        const s2 = [];
        for (let t3 = 0; t3 < n2.length; t3++) {
          let i2, l = n2[t3];
          {
            const t4 = e().astSync(l);
            let n3 = false;
            t4.walk(((e2) => {
              "nesting" === e2.type && (n3 = true);
            }));
            const r3 = t4.nodes[0];
            let o3 = false;
            r3.each(((e2) => "combinator" === e2.type && (o3 = true, false))), n3 ? o3 && r3.insertBefore(r3.at(0), e.nesting()) : (r3.insertBefore(r3.at(0), e.combinator({ value: " " })), r3.insertBefore(r3.at(0), e.nesting())), l = t4.toString();
          }
          let c = [], a = 0;
          if (e().astSync(l).walkNesting((() => {
            a++;
          })), a > 1 && o2.length > 1) c = combinationsWithSizeN(o2, a), i2 = c.length;
          else {
            i2 = o2.length;
            for (let e2 = 0; e2 < o2.length; e2++) {
              c.push([]);
              for (let t4 = 0; t4 < a; t4++) c[e2].push(o2[e2]);
            }
          }
          for (let t4 = 0; t4 < i2; t4++) {
            let n3 = 0;
            const o3 = e().astSync(l);
            o3.walk(((o4) => {
              if ("nesting" !== o4.type) return;
              let s3 = c[t4][n3];
              n3++, "root" === s3.type && 1 === s3.nodes.length && (s3 = s3.nodes[0]);
              const i3 = e().astSync(`:is(${s3.toString()})`), l2 = isSimpleSelector(s3.nodes[0]), a2 = isCompoundSelector(s3.nodes[0]), u = isSimpleSelector(o4), p = isCompoundSelector(o4);
              if (l2 && u) return void o4.replaceWith(s3.clone());
              if ((l2 || a2) && (u || p)) {
                const e2 = o4.parent;
                return l2 && "selector" === s3.type ? o4.replaceWith(s3.clone().nodes[0]) : o4.replaceWith(...s3.clone().nodes), void (e2 && e2.nodes.length > 1 && sortCompoundSelectorsInsideComplexSelector(e2));
              }
              if (l2) {
                const e2 = o4.parent;
                return o4.replaceWith(s3.clone().nodes[0]), void (e2 && sortCompoundSelectorsInsideComplexSelector(e2));
              }
              if (a2) {
                const e2 = o4.parent;
                return o4.replaceWith(...s3.clone().nodes), void (e2 && sortCompoundSelectorsInsideComplexSelector(e2));
              }
              if (nestingIsFirstAndOnlyInSelectorWithEitherSpaceOrChildCombinator(o4)) {
                const e2 = o4.parent;
                return o4.replaceWith(...s3.clone().nodes), void (e2 && sortCompoundSelectorsInsideComplexSelector(e2));
              }
              if (nestingIsNotInsideCompoundSelector(o4)) {
                const e2 = o4.parent;
                return o4.replaceWith(...s3.clone().nodes), void (e2 && sortCompoundSelectorsInsideComplexSelector(e2));
              }
              const d = o4.parent;
              r2.noIsPseudoSelector ? o4.replaceWith(...s3.clone().nodes) : o4.replaceWith(...i3.clone({}).nodes), d && sortCompoundSelectorsInsideComplexSelector(d);
            })), s2.push(o3.toString());
          }
        }
        return s2;
      }
      function isSimpleSelector(e2) {
        return "combinator" !== e2.type && !(e2.parent && e2.parent.nodes.length > 1);
      }
      function isCompoundSelector(e2, t2 = null) {
        if (isSimpleSelector(e2)) return false;
        if (!e2.parent) return false;
        if (!!e2.parent.nodes.find(((e3) => "combinator" === e3.type))) return false;
        return !(!!e2.parent.nodes.find(((e3) => "nesting" === e3.type)) && t2 && !isCompoundSelector(t2));
      }
      function nestingIsFirstAndOnlyInSelectorWithEitherSpaceOrChildCombinator(e2) {
        if (!e2.parent) return false;
        if (0 !== e2.parent.nodes.indexOf(e2)) return false;
        for (let t2 = 1; t2 < e2.parent.nodes.length; t2++) if ("combinator" === e2.parent.nodes[t2].type && " " !== e2.parent.nodes[t2].value && ">" !== e2.parent.nodes[t2].value) return false;
        return true;
      }
      function nestingIsNotInsideCompoundSelector(e2) {
        if (isSimpleSelector(e2)) return true;
        if (!e2.parent) return false;
        for (let t2 = 0; t2 < e2.parent.nodes.length; t2++) if ("nesting" !== e2.parent.nodes[t2].type && (e2.parent.nodes[t2].prev() || e2.parent.nodes[t2].next())) {
          if (e2.parent.nodes[t2].prev() && "combinator" !== e2.parent.nodes[t2].prev().type) return false;
          if (e2.parent.nodes[t2].next() && "combinator" !== e2.parent.nodes[t2].next().type) return false;
        }
        return true;
      }
      function transformNestRuleWithinRule(e2, t2, n2, r2, o2) {
        let s2 = [];
        try {
          s2 = mergeSelectors$1(t2.selectors, comma(e2.params), o2);
        } catch (r3) {
          return void e2.warn(n2, `Failed to parse selectors : "${t2.selector}" / "${e2.params}" with message: "${r3 instanceof Error ? r3.message : r3}"`);
        }
        if (!s2.length) return;
        shiftNodesBeforeParent(e2, t2);
        const i2 = t2.clone().removeAll().append(e2.nodes);
        i2.raws.semicolon = true, i2.selectors = s2, e2.replaceWith(i2), cleanupParent(t2), r2(i2, n2, o2);
      }
      function isValidNestRuleWithinRule(e2) {
        return comma(e2.params).every(((e3) => e3.split("&").length >= 2 && -1 === e3.indexOf("|")));
      }
      function transformRuleWithinRule$1(e2, t2, n2, r2) {
        let o2 = [];
        try {
          o2 = mergeSelectors$1(t2.selectors, e2.selectors, r2);
        } catch (r3) {
          return void e2.warn(n2, `Failed to parse selectors : "${t2.selector}" / "${e2.selector}" with message: "${r3 instanceof Error ? r3.message : r3}"`);
        }
        if (!o2.length) return;
        groupDeclarations(t2), shiftNodesBeforeParent(e2, t2), e2.selectors = o2;
        "rule" === e2.type && "rule" === t2.type && e2.selector === t2.selector && e2.append(...t2.nodes), cleanupParent(t2);
      }
      function isValidRuleWithinRule$1(e2) {
        return e2.selectors.every(((e3) => -1 === e3.indexOf("|")));
      }
      function walk$1(e2, t2, n2) {
        e2.each(((r2) => {
          const o2 = r2.parent;
          isNestRule(r2) && !n2.silenceAtNestWarning && e2.warn(t2, `\`@nest\` was removed from the CSS Nesting specification and will be removed from PostCSS Nesting in the next major version.
Change \`@nest ${r2.params} {}\` to \`${r2.params} {}\` to migrate to the latest standard.`), isRule(r2) && isRule(o2) && isValidRuleWithinRule$1(r2) ? transformRuleWithinRule$1(r2, o2, t2, n2) : isNestRule(r2) && isRule(o2) && isValidNestRuleWithinRule(r2) ? transformNestRuleWithinRule(r2, o2, t2, walk$1, n2) : isAtRule(r2) && isRule(o2) && isAtruleWithinRule$1(r2) ? atruleWithinRule$1(r2, o2, t2, walk$1, n2) : isAtRule(r2) && isAtRule(o2) && isAtruleWithinAtrule(r2, o2) && transformAtruleWithinAtrule(r2, o2), "nodes" in r2 && r2.nodes.length && walk$1(r2, t2, n2);
        }));
      }
      var creator$2 = (e2) => {
        const t2 = Object.assign({ noIsPseudoSelector: false, silenceAtNestWarning: false }, e2);
        return { postcssPlugin: "postcss-nesting", Rule(e3, { result: n2 }) {
          walk$1(e3, n2, t2), e3.selector.includes("&") && ampersandToScope$1(e3, n2);
        } };
      };
      creator$2.postcss = true;
      var i = e();
      function mergeSelectors(e2, t2, r2, o2) {
        let s2;
        try {
          s2 = n.resolveNestedSelector(i.astSync(t2), i.astSync(r2));
        } catch (n2) {
          return e2.warn(o2, `Failed to parse selectors : "${r2}" / "${t2}" with message: "${n2 instanceof Error ? n2.message : n2}"`), false;
        }
        return !!s2 && s2.toString();
      }
      function ampersandToScope(t2, n2) {
        {
          let r3 = t2.parent;
          for (; r3; ) {
            if ("rule" === r3.type) return;
            if (isAtRule(r3) && "scope" === r3.name) return;
            r3 = r3.parent;
          }
          try {
            let n3 = false;
            if (e().astSync(t2.selector).walkNesting((() => (n3 = true, false))), !n3) return;
          } catch (e2) {
            return void t2.warn(n2, `Failed to parse selector : "${t2.selector}" with message: "${e2 instanceof Error ? e2.message : e2}"`);
          }
        }
        const r2 = mergeSelectors(t2, t2.selector, ":scope", n2);
        r2 && (t2.selector = r2);
      }
      function atruleWithinRule(e2, t2, n2, r2) {
        if (shiftNodesBeforeParent(e2, t2), e2.nodes) {
          const o2 = t2.clone().removeAll().append(e2.nodes);
          e2.append(o2), cleanupParent(t2), r2(o2, n2);
        } else cleanupParent(t2);
      }
      function isAtruleWithinRule(e2) {
        return s.includes(e2.name);
      }
      function transformRuleWithinRule(e2, t2, n2) {
        const r2 = mergeSelectors(e2, e2.selector, t2.selector, n2);
        if (!r2) return;
        shiftNodesBeforeParent(e2, t2), e2.selector = r2;
        "rule" === e2.type && "rule" === t2.type && e2.selector === t2.selector && e2.append(...t2.nodes), cleanupParent(t2);
      }
      function isValidRuleWithinRule(e2) {
        return e2.selectors.every(((e3) => -1 === e3.indexOf("|")));
      }
      function walk(e2, t2) {
        e2.each(((e3) => {
          const n2 = e3.parent;
          isRule(e3) && isRule(n2) && isValidRuleWithinRule(e3) ? transformRuleWithinRule(e3, n2, t2) : isAtRule(e3) && isRule(n2) && isAtruleWithinRule(e3) && atruleWithinRule(e3, n2, t2, walk), "nodes" in e3 && e3.nodes.length && walk(e3, t2);
        }));
      }
      var creator$1 = () => ({ postcssPlugin: "postcss-nesting", Rule(e2, { result: t2 }) {
        walk(e2, t2), e2.selector.includes("&") && ampersandToScope(e2, t2);
      }, AtRule: { nest(e2) {
        throw e2.error(`\`@nest\` was removed from the CSS Nesting specification and will be removed from PostCSS Nesting in the next major version.
Change \`@nest ${e2.params} {}\` to \`${e2.params} {}\` to migrate to the latest standard.`);
      } } });
      creator$1.postcss = true;
      var creator = (e2) => {
        const t2 = Object.assign({ edition: "2024-02" }, e2);
        switch (t2.edition) {
          case "2021":
            return creator$2(e2);
          case "2024-02":
            return creator$1();
          default:
            throw new Error(`Invalid edition: ${t2.edition}`);
        }
      };
      creator.postcss = true, module.exports = creator;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/nesting.js
  var require_nesting2 = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/nesting.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.nesting = exports.default = void 0;
      var _postcssIsPseudoClass = _interopRequireDefault(require_dist3());
      var _postcssNesting = _interopRequireDefault(require_dist5());
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var {
        Rule: applyPostCSSNesting
      } = (0, _postcssNesting.default)();
      var matcher = /:is\((?:section|:root)\b/;
      var nesting = exports.nesting = (0, _postcss_plugin.default)("marpit-postcss-nesting", () => (root, helpers) => {
        const rules = [];
        root.walk((node) => {
          if (node.type !== "rule") return;
          rules.push(node);
          node.__marpitNestingOriginalSelector = node.selector;
        });
        root.walkRules((rule) => applyPostCSSNesting(rule, helpers));
        const {
          Rule: applyPostCSSIsPseudoClass
        } = (0, _postcssIsPseudoClass.default)({
          onComplexSelector: "warning"
        }).prepare();
        for (const rule of rules) {
          if (rule.__marpitNestingOriginalSelector !== rule.selector && matcher.test(rule.selector)) {
            applyPostCSSIsPseudoClass(rule, helpers);
          }
          delete rule.__marpitNestingOriginalSelector;
        }
      });
      var _default = exports.default = nesting;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/pagination.js
  var require_pagination = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/pagination.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.pagination = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var pagination = exports.pagination = (0, _postcss_plugin.default)("marpit-postcss-pagination", () => (css) => {
        css.walkRules((rule) => {
          if (rule.selectors.some((selector) => /^section(?![\w-])[^\s>+~]*::?after$/.test(selector.replace(/\[.*?\]/g, "")))) rule.walkDecls("content", (decl) => {
            if (!decl.value.includes("attr(data-marpit-pagination)")) decl.replaceWith(`${decl.raw("before")}/* ${decl.toString()}; */`);
          });
        });
      });
      var _default = exports.default = pagination;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/printable.js
  var require_printable = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/printable.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.printable = exports.postprocess = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var marpitPrintContainerStyle = `
html, body {
  background-color: #fff;
  margin: 0;
  page-break-inside: avoid;
  break-inside: avoid-page;
}
`.trim();
      var printable = exports.printable = (0, _postcss_plugin.default)("marpit-postcss-printable", (opts) => (css) => {
        css.walkAtRules("media", (rule) => {
          if (rule.params === "marpit-print") rule.remove();
        });
        css.first.before(`
@page {
  size: ${opts.width} ${opts.height};
  margin: 0;
}

@media marpit-print {
  section {
    page-break-before: always;
    break-before: page;
  }

  section, section * {
    -webkit-print-color-adjust: exact !important;
    animation-delay: 0s !important;
    animation-duration: 0s !important;
    color-adjust: exact !important;
    print-color-adjust: exact !important;
    transition: none !important;
  }

  :marpit-container > svg[data-marpit-svg] {
    display: block;
    height: 100vh;
    width: 100vw;
  }
}
`.trim());
      });
      var postprocess = exports.postprocess = (0, _postcss_plugin.default)("marpit-postcss-printable-postprocess", () => (css) => css.walkAtRules("media", (rule) => {
        if (rule.params !== "marpit-print") return;
        rule.params = "print";
        rule.first.before(marpitPrintContainerStyle);
      }));
      var _default = exports.default = printable;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/pseudo_selector/prepend.js
  var require_prepend = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/pseudo_selector/prepend.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.pseudoSelectorPrepend = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var pseudoSelectorPrepend = exports.pseudoSelectorPrepend = (0, _postcss_plugin.default)("marpit-postcss-pseudo-selector-prepend", () => (css) => css.walkRules((rule) => {
        const {
          type,
          name
        } = rule.parent || {};
        if (type === "atrule" && name === "keyframes") return;
        rule.selectors = rule.selectors.map((selector) => {
          if (/^section(?![\w-])/.test(selector)) return `:marpit-container > :marpit-slide${selector.slice(7)}`;
          if (selector.startsWith(":marpit-container")) return selector;
          return `:marpit-container > :marpit-slide ${selector}`;
        });
      }));
      var _default = exports.default = pseudoSelectorPrepend;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/pseudo_selector/replace.js
  var require_replace2 = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/pseudo_selector/replace.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.pseudoSelectorReplace = exports.default = void 0;
      var _cssesc = _interopRequireDefault(require_cssesc());
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      var _wrap_array = require_wrap_array();
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var buildSelector = (elms) => elms.map((e) => {
        const classes = new Set((e.class || "").split(/\s+/).filter((c) => c));
        let element = [e.tag, ...classes].map((c) => (0, _cssesc.default)(c, {
          isIdentifier: true
        })).join(".");
        if (e.id) element += `#${(0, _cssesc.default)(e.id, {
          isIdentifier: true
        })}`;
        return element;
      }).join(" > ");
      var pseudoSelectorReplace = exports.pseudoSelectorReplace = (0, _postcss_plugin.default)("marpit-postcss-pseudo-selector-replace", (elements, slideElements = {
        tag: "section"
      }) => {
        const container = buildSelector([...(0, _wrap_array.wrapArray)(elements)]);
        const section = buildSelector([...(0, _wrap_array.wrapArray)(slideElements)]);
        return (css) => css.walkRules((rule) => {
          rule.selectors = rule.selectors.map((selector) => selector.replace(/:marpit-container(?![\w-])/g, container).replace(/:marpit-slide(?![\w-])/g, section).replace(/^\s*>\s*/, ""));
        });
      });
      var _default = exports.default = pseudoSelectorReplace;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/root/font_size.js
  var require_font_size = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/root/font_size.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.rootFontSizeCustomProp = exports.rootFontSize = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var rootFontSizeCustomProp = exports.rootFontSizeCustomProp = "--marpit-root-font-size";
      var rootFontSize = exports.rootFontSize = (0, _postcss_plugin.default)("marpit-postcss-root-font-size", () => (css, postcss) => css.walkRules((rule) => {
        const injectSelector = /* @__PURE__ */ new Set();
        for (const selector of rule.selectors) {
          const parentSelectors = selector.split(/(\s+|\s*[>~+]\s*)/);
          const targetSelector = parentSelectors.pop();
          const delimiterMatched = targetSelector.match(/[.:#[]/);
          const target = delimiterMatched ? targetSelector.slice(0, delimiterMatched.index) : targetSelector;
          if (target === "section" || target.endsWith("*") || target === "") {
            injectSelector.add([
              ...parentSelectors,
              target === "section" ? "section" : ":marpit-container > :marpit-slide section",
              // Universal selector is targeted to the children `section` of root `section`
              delimiterMatched ? targetSelector.slice(delimiterMatched.index) : ""
            ].join(""));
          }
        }
        if (injectSelector.size === 0) return;
        const injectRule = postcss.rule({
          selectors: [...injectSelector.values()]
        });
        rule.walkDecls("font-size", (decl) => {
          injectRule.append(decl.clone({
            prop: rootFontSizeCustomProp
          }));
        });
        if (injectRule.nodes.length > 0) rule.parent.insertAfter(rule, injectRule);
      }));
      var _default = exports.default = rootFontSize;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/root/increasing_specificity.js
  var require_increasing_specificity = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/root/increasing_specificity.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.rootIncreasingSpecificity = exports.pseudoClass = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var pseudoClass = exports.pseudoClass = ":marpit-root";
      var matcher = new RegExp(`\\b(?:section)?${pseudoClass}\\b`, "g");
      var rootIncreasingSpecificity = exports.rootIncreasingSpecificity = (0, _postcss_plugin.default)("marpit-postcss-root-increasing-specificity", () => (css) => css.walkRules((rule) => {
        rule.selectors = rule.selectors.map((selector) => selector.replace(matcher, ":where(section):not([\\20 root])"));
      }));
      var _default = exports.default = rootIncreasingSpecificity;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/root/rem.js
  var require_rem = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/root/rem.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.rem = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      var _font_size = require_font_size();
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var skipParsingMatcher = /("[^"]*"|'[^']*'|(?:attr|url|var)\([^)]*\))/g;
      var rem = exports.rem = (0, _postcss_plugin.default)("marpit-postcss-rem", () => (css) => css.walkDecls((decl) => {
        decl.value = decl.value.split(skipParsingMatcher).map((v, i) => {
          if (i % 2) return v;
          return v.replace(/(\d*\.?\d+)rem\b/g, (_, num) => `calc(var(${_font_size.rootFontSizeCustomProp}, 1rem) * ${num})`);
        }).join("");
      }));
      var _default = exports.default = rem;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/root/replace.js
  var require_replace3 = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/root/replace.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.rootReplace = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var rootReplace = exports.rootReplace = (0, _postcss_plugin.default)("marpit-postcss-root-replace", ({
        pseudoClass
      } = {}) => (css) => css.walkRules((rule) => {
        rule.selectors = rule.selectors.map((selector) => selector.replace(/(^|[\s>+~(])(?:section)?:root\b/g, (_, s) => `${s}section${pseudoClass || ""}`));
      }));
      var _default = exports.default = rootReplace;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/meta.js
  var require_meta = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/meta.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.meta = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var meta = exports.meta = (0, _postcss_plugin.default)("marpit-postcss-meta", (opts = {}) => (css, {
        result
      }) => {
        const metaType = opts.metaType || {};
        result.marpitMeta = result.marpitMeta || {};
        css.walkComments((comment) => {
          comment.text.slice(0).replace(/^[*!\s]*@([\w-]+)\s+(.+)$/gim, (_, metaName, value) => {
            if (metaType[metaName] === Array) {
              result.marpitMeta[metaName] = [...result.marpitMeta[metaName] || [], value];
            } else {
              result.marpitMeta[metaName] = value;
            }
          });
        });
      });
      var _default = exports.default = meta;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/section_size.js
  var require_section_size = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/section_size.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.sectionSize = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var sectionSize = exports.sectionSize = (0, _postcss_plugin.default)("marpit-postcss-section-size", ({
        preferedPseudoClass
      } = {}) => {
        const rootSectionMatcher = new RegExp(`^section${preferedPseudoClass ? `(${preferedPseudoClass})?` : ""}$`);
        return (css, {
          result
        }) => {
          const originalSize = result.marpitSectionSize || {};
          const detectedSize = {};
          const preferedSize = {};
          let matched;
          css.walkRules((rule) => {
            if (rule.selectors.some((s) => {
              matched = s.match(rootSectionMatcher);
              return !!matched;
            })) {
              rule.walkDecls(/^(width|height)$/, (decl) => {
                const {
                  prop
                } = decl;
                const value = decl.value.trim();
                if (matched[1]) {
                  preferedSize[prop] = value;
                } else {
                  detectedSize[prop] = value;
                }
              });
            }
          });
          const width = preferedSize.width || detectedSize.width || originalSize.width;
          const height = preferedSize.height || detectedSize.height || originalSize.height;
          result.marpitSectionSize = {
            ...originalSize
          };
          if (width) result.marpitSectionSize.width = width;
          if (height) result.marpitSectionSize.height = height;
        };
      });
      var _default = exports.default = sectionSize;
    }
  });

  // node_modules/@marp-team/marpit/lib/theme/symbol.js
  var require_symbol = __commonJS({
    "node_modules/@marp-team/marpit/lib/theme/symbol.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = void 0;
      var _default = exports.default = /* @__PURE__ */ Symbol("skipThemeValidation");
    }
  });

  // node_modules/@marp-team/marpit/lib/theme.js
  var require_theme = __commonJS({
    "node_modules/@marp-team/marpit/lib/theme.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = void 0;
      var _postcss = _interopRequireDefault(require_postcss());
      var _parse = _interopRequireDefault(require_parse6());
      var _meta = _interopRequireDefault(require_meta());
      var _nesting = _interopRequireDefault(require_nesting2());
      var _increasing_specificity = require_increasing_specificity();
      var _replace = _interopRequireDefault(require_replace3());
      var _section_size = _interopRequireDefault(require_section_size());
      var _symbol = _interopRequireDefault(require_symbol());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var absoluteUnits = {
        cm: (v) => v * 960 / 25.4,
        in: (v) => v * 96,
        mm: (v) => v * 96 / 25.4,
        pc: (v) => v * 16,
        pt: (v) => v * 4 / 3,
        px: (v) => v,
        q: (v) => v * 24 / 25.4
      };
      var convertToPixel = (value) => {
        if (typeof value !== "string") return void 0;
        const matched = value.match(/^(-?[.0-9]+)([a-z]+)$/i);
        if (!matched) return void 0;
        const [, num, unit] = matched;
        const parsed = Number.parseFloat(num);
        if (Number.isNaN(parsed)) return void 0;
        const conv = absoluteUnits[unit.toLowerCase()];
        return conv ? conv(parsed) : void 0;
      };
      var memoizeProp = (name) => `${name}Memoized`;
      var reservedMetaType = {
        theme: String
      };
      var Theme = class _Theme {
        /**
         * Create a Theme instance.
         *
         * You should use {@link Theme.fromCSS} unless there is some particular
         * reason.
         *
         * @param {string} name The name of theme.
         * @param {string} css The content of CSS.
         * @hideconstructor
         */
        constructor(name, css) {
          this.name = name;
          this.css = css;
          this.meta = Object.freeze({});
          this.importRules = [];
          this.width = void 0;
          this.height = void 0;
          this.memoizeInit("width");
          this.memoizeInit("height");
        }
        /**
         * Create a Theme instance from Marpit theme CSS.
         *
         * @alias Theme.fromCSS
         * @param {string} cssString The string of Marpit theme CSS. It requires
         *     `@theme` meta comment.
         * @param {Object} [opts]
         * @param {Object} [opts.metaType] An object for defined types for metadata.
         * @param {boolean} [opts.cssNesting=false] Enable support for CSS nesting.
         * @returns {Theme} A created {@link Theme} instance.
         */
        static fromCSS(cssString, opts = {}) {
          const metaType = {
            ...opts.metaType || {},
            ...reservedMetaType
          };
          const {
            css,
            result
          } = (0, _postcss.default)([!!opts.cssNesting && _nesting.default, (0, _meta.default)({
            metaType
          }), (0, _replace.default)({
            pseudoClass: _increasing_specificity.pseudoClass
          }), (0, _section_size.default)({
            preferedPseudoClass: _increasing_specificity.pseudoClass
          }), _parse.default].filter((p) => p)).process(cssString);
          if (!opts[_symbol.default] && !result.marpitMeta.theme) throw new Error("Marpit theme CSS requires @theme meta.");
          const theme = new _Theme(result.marpitMeta.theme, css);
          theme.importRules = [...result.marpitImport];
          theme.meta = Object.freeze({
            ...result.marpitMeta
          });
          Object.assign(theme, {
            ...result.marpitSectionSize
          });
          return Object.freeze(theme);
        }
        /**
         * The converted width into pixel.
         *
         * @alias Theme#widthPixel
         * @type {number|undefined}
         * @readonly
         */
        get widthPixel() {
          return this.memoize("width", convertToPixel);
        }
        /**
         * The converted height into pixel.
         *
         * @alias Theme#heightPixel
         * @type {number|undefined}
         * @readonly
         */
        get heightPixel() {
          return this.memoize("height", convertToPixel);
        }
        /** @private */
        memoize(prop, func) {
          if (this[memoizeProp(prop)].has(this[prop])) return this[memoizeProp(prop)].get(this[prop]);
          const converted = func(this[prop]);
          this[memoizeProp(prop)].set(this[prop], converted);
          return converted;
        }
        /** @private */
        memoizeInit(prop) {
          if (!this[memoizeProp(prop)]) Object.defineProperty(this, memoizeProp(prop), {
            value: /* @__PURE__ */ new Map()
          });
        }
      };
      var _default = exports.default = Theme;
    }
  });

  // node_modules/@marp-team/marpit/lib/theme/scaffold.js
  var require_scaffold = __commonJS({
    "node_modules/@marp-team/marpit/lib/theme/scaffold.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.scaffoldTheme = exports.default = void 0;
      var _theme = _interopRequireDefault(require_theme());
      var _symbol = _interopRequireDefault(require_symbol());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var css = `
section {
  width: 1280px;
  height: 720px;

  box-sizing: border-box;
  overflow: hidden;
  position: relative;

  scroll-snap-align: center center;

  -webkit-text-size-adjust: 100%;
  text-size-adjust: 100%;
}

section::after {
  bottom: 0;
  content: attr(data-marpit-pagination);
  padding: inherit;
  pointer-events: none;
  position: absolute;
  right: 0;
}

section:not([data-marpit-pagination])::after {
  display: none;
}

/* Normalization */
:where(h1) {
  font-size: 2em;
  margin-block: 0.67em;
}

video::-webkit-media-controls {
  will-change: transform;
}
`.trim();
      var scaffoldTheme = exports.scaffoldTheme = _theme.default.fromCSS(css, {
        [_symbol.default]: true
      });
      var _default = exports.default = scaffoldTheme;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/scaffold.js
  var require_scaffold2 = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/scaffold.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.scaffold = exports.default = void 0;
      var _scaffold = require_scaffold();
      var _before = _interopRequireDefault(require_before());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var scaffold = exports.scaffold = Object.defineProperty({
        ...(0, _before.default)(_scaffold.scaffoldTheme.css)
      }, "postcssPlugin", {
        value: "marpit-pack-scaffold"
      });
      var _default = exports.default = scaffold;
    }
  });

  // node_modules/@marp-team/marpit/lib/postcss/svg_backdrop.js
  var require_svg_backdrop = __commonJS({
    "node_modules/@marp-team/marpit/lib/postcss/svg_backdrop.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.svgBackdrop = exports.default = void 0;
      var _postcss_plugin = _interopRequireDefault(require_postcss_plugin());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var backdropMatcher = /(?:\b|^)::backdrop$/;
      var svgBackdrop = exports.svgBackdrop = (0, _postcss_plugin.default)("marpit-postcss-svg-backdrop", () => (css, postcss) => {
        css.walkRules((rule) => {
          const injectSelectors = /* @__PURE__ */ new Set();
          for (const selector of rule.selectors) {
            if (!selector.match(backdropMatcher)) continue;
            const delimiterMatched = selector.match(/[.:#[]/);
            const target = selector.slice(0, delimiterMatched.index);
            if (target === "section" || target === "") {
              const delimiter = selector.slice(delimiterMatched.index, -10);
              injectSelectors.add(`:marpit-container > svg[data-marpit-svg]${delimiter}`);
            }
          }
          if (injectSelectors.size > 0 && rule.nodes.length > 0) {
            rule.parent.insertAfter(rule, postcss.atRule({
              name: "media",
              params: "screen",
              nodes: [postcss.rule({
                selectors: [...injectSelectors.values()],
                nodes: rule.nodes
              })]
            }));
          }
        });
      });
      var _default = exports.default = svgBackdrop;
    }
  });

  // node_modules/@marp-team/marpit/lib/theme_set.js
  var require_theme_set = __commonJS({
    "node_modules/@marp-team/marpit/lib/theme_set.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = void 0;
      var _postcss = _interopRequireDefault(require_postcss());
      var _advanced_background = _interopRequireDefault(require_advanced_background());
      var _after = _interopRequireDefault(require_after());
      var _before = _interopRequireDefault(require_before());
      var _container_query = _interopRequireWildcard(require_container_query());
      var _hoisting = _interopRequireDefault(require_hoisting());
      var _replace = _interopRequireDefault(require_replace());
      var _suppress = _interopRequireDefault(require_suppress());
      var _nesting = _interopRequireDefault(require_nesting2());
      var _pagination = _interopRequireDefault(require_pagination());
      var _printable = _interopRequireWildcard(require_printable());
      var _prepend = _interopRequireDefault(require_prepend());
      var _replace2 = _interopRequireDefault(require_replace2());
      var _font_size = _interopRequireDefault(require_font_size());
      var _increasing_specificity = _interopRequireWildcard(require_increasing_specificity());
      var _rem = _interopRequireDefault(require_rem());
      var _replace3 = _interopRequireDefault(require_replace3());
      var _scaffold = _interopRequireDefault(require_scaffold2());
      var _svg_backdrop = _interopRequireDefault(require_svg_backdrop());
      var _theme = _interopRequireDefault(require_theme());
      var _scaffold2 = _interopRequireDefault(require_scaffold());
      function _interopRequireWildcard(e, t) {
        if ("function" == typeof WeakMap) var r = /* @__PURE__ */ new WeakMap(), n = /* @__PURE__ */ new WeakMap();
        return (_interopRequireWildcard = function(e2, t2) {
          if (!t2 && e2 && e2.__esModule) return e2;
          var o, i, f = { __proto__: null, default: e2 };
          if (null === e2 || "object" != typeof e2 && "function" != typeof e2) return f;
          if (o = t2 ? n : r) {
            if (o.has(e2)) return o.get(e2);
            o.set(e2, f);
          }
          for (const t3 in e2) "default" !== t3 && {}.hasOwnProperty.call(e2, t3) && ((i = (o = Object.defineProperty) && Object.getOwnPropertyDescriptor(e2, t3)) && (i.get || i.set) ? o(f, t3, i) : f[t3] = e2[t3]);
          return f;
        })(e, t);
      }
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var defaultOptions = {
        cssNesting: false
      };
      var _plugins;
      var ThemeSet = class {
        /**
         * Create a ThemeSet instance.
         *
         * @param {Object} [opts]
         * @param {boolean} [opts.cssNesting=false] Enable CSS nesting support.
         */
        constructor(opts = defaultOptions) {
          __privateAdd(this, _plugins, []);
          this.default = void 0;
          this.metaType = {};
          this.cssNesting = !!opts.cssNesting;
          Object.defineProperty(this, "themeMap", {
            value: /* @__PURE__ */ new Map()
          });
        }
        /**
         * Return the number of themes.
         *
         * @type {number}
         * @readonly
         */
        get size() {
          return this.themeMap.size;
        }
        /**
         * Add theme CSS from string.
         *
         * @param {string} css The theme CSS string.
         * @returns {Theme} A created {@link Theme} instance.
         * @throws Will throw an error if the theme name is not specified by `@theme`
         *     metadata.
         */
        add(css) {
          const theme = _theme.default.fromCSS(css, {
            metaType: this.metaType,
            cssNesting: this.cssNesting
          });
          this.addTheme(theme);
          return theme;
        }
        /**
         * Add theme instance.
         *
         * @param {Theme} theme The theme instance.
         * @throws Will throw an error if the theme name is not specified.
         */
        addTheme(theme) {
          if (!(theme instanceof _theme.default)) throw new Error("ThemeSet can add only an instance of Theme.");
          if (typeof theme.name !== "string") throw new Error("An instance of Theme requires name.");
          this.themeMap.set(theme.name, theme);
        }
        /**
         * Removes all themes from a {@link themeSet} object.
         */
        clear() {
          return this.themeMap.clear();
        }
        /**
         * Remove a specific named theme from a {@link themeSet} object.
         *
         * @param {string} name The theme name to delete.
         * @returns {boolean} Returns `true` if a theme in current {@link ThemeSet}
         *     existed and has been removed, or `false` if the theme does not exist.
         */
        delete(name) {
          return this.themeMap.delete(name);
        }
        /**
         * Returns a specific named theme.
         *
         * @param {string} name The theme name to get.
         * @param {boolean} [fallback=false] If true, return instance's default theme
         *     or scaffold theme when specified theme cannot find.
         * @returns {Theme|undefined} Returns specified or fallback theme, or
         *     `undefined` if `fallback` is false and the specified theme has not
         *     existed.
         */
        get(name, fallback = false) {
          const theme = this.themeMap.get(name);
          return fallback ? theme || this.default || _scaffold2.default : theme;
        }
        /**
         * Returns value(s) of specified metadata from a theme. It considers `@import`
         * and `@import-theme` rules in getting meta value. On the other hand, the
         * default theme specified by the instance is not considered.
         *
         * To support metadata with array type, it will merge into a flatten array
         * when the all of got valid values that includes imported themes are array.
         *
         * @param {string|Theme} theme The theme name or instance.
         * @param {string} meta The meta name to get.
         * @returns {string|string[]|undefined}
         */
        getThemeMeta(theme, meta) {
          const themeInstance = theme instanceof _theme.default ? theme : this.get(theme);
          const metas = themeInstance ? this.resolveImport(themeInstance).map((t) => t.meta[meta]).filter((m) => m) : [];
          if (metas.length > 0 && metas.every((m) => Array.isArray(m))) {
            const mergedArray = [];
            for (const m of metas) mergedArray.unshift(...m);
            return mergedArray;
          }
          return metas[0];
        }
        /**
         * Returns the value of specified property name from a theme. It considers
         * `@import` and `@import-theme` rules in getting value.
         *
         * It will fallback the reference object into the instance's default theme or
         * scaffold theme when the specified theme is `undefined`.
         *
         * @param {string|Theme|undefined} theme The theme name or instance.
         * @param {string} prop The property name to get.
         * @returns {*}
         */
        getThemeProp(theme, prop) {
          const themeInstance = theme instanceof _theme.default ? theme : this.get(theme);
          const props = themeInstance ? this.resolveImport(themeInstance).map((t) => t[prop]) : [];
          return [...props, this.default && this.default[prop], _scaffold2.default[prop]].find((t) => t);
        }
        /**
         * Returns a boolean indicating whether a specific named theme exists or not.
         *
         * @param {string} name The theme name.
         * @returns {boolean} Returns `true` if a specific named theme exists,
         *     otherwise `false`.
         */
        has(name) {
          return this.themeMap.has(name);
        }
        /**
         * Convert registered theme CSS into usable in the rendered markdown by
         * {@link Marpit#render}.
         *
         * **This method is designed for internal use by {@link Marpit} class.** Use
         * {@link Marpit#render} instead unless there is some particular reason.
         *
         * @param {string|undefined} name The theme name. It will use the instance's
         *     default theme or scaffold theme when a specific named theme does not
         *     exist.
         * @param {Object} [opts] The option object passed by {@link Marpit#render}.
         * @param {string} [opts.after] A CSS string to append into after theme.
         * @param {string} [opts.before] A CSS string to prepend into before theme.
         * @param {Element[]} [opts.containers] Container elements wrapping whole
         *     slide deck.
         * @param {boolean|string|string[]} [opts.containerQuery] Enable CSS container
         *     query by setting `true`. You can also specify the name of container for
         *     CSS container query used by the `@container` at-rule in child elements.
         * @param {boolean} [opts.printable] Make style printable to PDF.
         * @param {Marpit~InlineSVGOptions} [opts.inlineSVG] Apply a hierarchy of
         *     inline SVG to CSS selector by setting `true`. _(Experimental)_
         * @return {string} The converted CSS string.
         */
        pack(name, opts = {}) {
          const theme = this.get(name, true);
          const inlineSVGOpts = opts.inlineSVG || {};
          const slideElements = [...inlineSVGOpts.enabled ? [{
            tag: "svg"
          }, {
            tag: "foreignObject"
          }] : [], {
            tag: "section"
          }];
          const containerName = typeof opts.containerQuery === "string" || Array.isArray(opts.containerQuery) ? opts.containerQuery : void 0;
          const runPostCSS = (css, plugins) => (0, _postcss.default)([this.cssNesting && (0, _nesting.default)(), ...plugins].filter((p) => p)).process(css).css;
          const normalizeExtraCSS = (css) => {
            if (!css) return void 0;
            try {
              return runPostCSS(css, [(0, _suppress.default)(this)]);
            } catch {
              return void 0;
            }
          };
          const after = normalizeExtraCSS(opts.after);
          const before = normalizeExtraCSS(opts.before);
          return runPostCSS(theme.css, [before && (0, _before.default)(before), after && (0, _after.default)(after), opts.containerQuery && (0, _container_query.default)(containerName), _hoisting.default, (0, _replace.default)(this), opts.printable && (0, _printable.default)({
            width: this.getThemeProp(theme, "width"),
            height: this.getThemeProp(theme, "height")
          }), theme !== _scaffold2.default && _scaffold.default, inlineSVGOpts.enabled && _advanced_background.default, inlineSVGOpts.enabled && inlineSVGOpts.backdropSelector && _svg_backdrop.default, _pagination.default, (0, _replace3.default)({
            pseudoClass: _increasing_specificity.pseudoClass
          }), _font_size.default, _prepend.default, (0, _replace2.default)(opts.containers, slideElements), _increasing_specificity.default, opts.printable && _printable.postprocess, opts.containerQuery && _container_query.postprocess, _rem.default, _hoisting.default, ...__privateGet(this, _plugins)]);
        }
        /**
         * Returns a `Iterator` object that contains registered themes to current
         * instance.
         *
         * @returns {Iterator.<Theme>}
         */
        themes() {
          return this.themeMap.values();
        }
        /**
         * Resolves `@import` and `@import-theme` and returns an array of using theme
         * instances.
         *
         * @private
         * @param {Theme} theme Theme instance
         * @returns {Theme[]}
         */
        resolveImport(theme, importedThemes = []) {
          const {
            name
          } = theme;
          if (importedThemes.includes(name)) throw new Error(`Circular "${name}" theme import is detected.`);
          const resolvedThemes = [theme];
          theme.importRules.forEach((m) => {
            const importTheme = this.get(m.value);
            if (importTheme) resolvedThemes.push(...this.resolveImport(importTheme, [...importedThemes, name].filter((n) => n)));
          });
          return resolvedThemes.filter((v) => v);
        }
        /**
         * Register an additional PostCSS plugin for processing the theme CSS.
         *
         * @private
         * @param {Function} plugin A PostCSS plugin function to register.
         * @return {ThemeSet} The current ThemeSet instance for chainable.
         */
        use(plugin) {
          __privateGet(this, _plugins).push(plugin);
          return this;
        }
      };
      _plugins = new WeakMap();
      var _default = exports.default = ThemeSet;
    }
  });

  // node_modules/@marp-team/marpit/lib/marpit.js
  var require_marpit = __commonJS({
    "node_modules/@marp-team/marpit/lib/marpit.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      exports.default = void 0;
      var _markdownIt = _interopRequireDefault(require_index_cjs4());
      var _element = require_element();
      var _wrap_array = require_wrap_array();
      var _background_image = _interopRequireDefault(require_background_image());
      var _collect = _interopRequireDefault(require_collect());
      var _comment = _interopRequireDefault(require_comment2());
      var _container = _interopRequireDefault(require_container2());
      var _apply = _interopRequireDefault(require_apply2());
      var _parse = _interopRequireDefault(require_parse3());
      var _fragment = _interopRequireDefault(require_fragment());
      var _header_and_footer = _interopRequireDefault(require_header_and_footer());
      var _heading_divider = _interopRequireDefault(require_heading_divider());
      var _image = _interopRequireDefault(require_image());
      var _inline_svg = _interopRequireDefault(require_inline_svg());
      var _slide = _interopRequireWildcard(require_slide());
      var _slide_container = _interopRequireDefault(require_slide_container());
      var _assign = _interopRequireDefault(require_assign());
      var _parse2 = _interopRequireDefault(require_parse5());
      var _sweep = _interopRequireDefault(require_sweep());
      var _theme_set = _interopRequireDefault(require_theme_set());
      function _interopRequireWildcard(e, t) {
        if ("function" == typeof WeakMap) var r = /* @__PURE__ */ new WeakMap(), n = /* @__PURE__ */ new WeakMap();
        return (_interopRequireWildcard = function(e2, t2) {
          if (!t2 && e2 && e2.__esModule) return e2;
          var o, i, f = { __proto__: null, default: e2 };
          if (null === e2 || "object" != typeof e2 && "function" != typeof e2) return f;
          if (o = t2 ? n : r) {
            if (o.has(e2)) return o.get(e2);
            o.set(e2, f);
          }
          for (const t3 in e2) "default" !== t3 && {}.hasOwnProperty.call(e2, t3) && ((i = (o = Object.defineProperty) && Object.getOwnPropertyDescriptor(e2, t3)) && (i.get || i.set) ? o(f, t3, i) : f[t3] = e2[t3]);
          return f;
        })(e, t);
      }
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var defaultOptions = {
        anchor: true,
        container: _element.marpitContainer,
        cssContainerQuery: false,
        cssNesting: true,
        headingDivider: false,
        lang: void 0,
        looseYAML: false,
        markdown: void 0,
        printable: true,
        slideContainer: false,
        inlineSVG: false
      };
      var defaultInlineSVGOptions = {
        enabled: true,
        backdropSelector: true
      };
      var _markdown;
      var Marpit = class {
        /**
         * @typedef {Object} Marpit~InlineSVGOptions
         * @property {boolean} [enabled=true] Whether inline SVG mode is enabled.
         * @property {boolean} [backdropSelector=true] Whether `::backdrop` selector
         *     support is enabled. If enabled, the `::backdrop` CSS selector will
         *     match to the SVG container element.
         */
        /**
         * Convert slide page index into anchor string.
         *
         * @callback Marpit~AnchorCallback
         * @param {number} index Slide page index, beginning from zero.
         * @returns {string} The text of anchor for id attribute, without prefix `#`.
         */
        /**
         * Create a Marpit instance.
         *
         * @param {Object} [opts]
         * @param {boolean|Marpit~AnchorCallback} [opts.anchor=true] Set the page
         *     number as anchor of each slides (`id` attribute). You can customize the
         *     anchor text by defining a custom callback function.
         * @param {false|Element|Element[]}
         *     [opts.container={@link module:element.marpitContainer}] Container
         *     element(s) wrapping whole slide deck.
         * @param {boolean|string|string[]} [opts.cssContainerQuery=false] Set whether
         *     to enable CSS container query (`@container`). By setting the string or
         *     string array, you can specify the container name(s) for the CSS
         *     container.
         * @param {boolean} [opts.cssNesting=true] Enable CSS nesting support. If
         *     enabled, Marpit will try to make flatten the CSS with nested rules
         *     before rendering, to make it compatible with Marpit preprocessings.
         * @param {false|number|number[]} [opts.headingDivider=false] Start a new
         *     slide page at before of headings. it would apply to headings whose
         *     larger than or equal to the specified level if a number is given, or
         *     ONLY specified levels if a number array.
         * @param {string} [opts.lang] Set the default `lang` attribute of each slide.
         *     It can override by `lang` global directive in the Markdown.
         * @param {boolean} [opts.looseYAML=false] Allow loose YAML parsing in
         *     built-in directives, and custom directives defined in current instance.
         * @param {MarkdownIt|string|Object|Array} [opts.markdown] An instance of
         *     markdown-it or its constructor option(s) for wrapping. Marpit will
         *     create its instance based on CommonMark when omitted.
         * @param {boolean} [opts.printable=true] Make style printable to PDF.
         * @param {false|Element|Element[]} [opts.slideContainer=false] Container
         *     element(s) wrapping each slide sections.
         * @param {boolean|Marpit~InlineSVGOptions} [opts.inlineSVG=false] Wrap each
         *     slide sections by inline SVG. _(Experimental)_
         */
        constructor(opts = {}) {
          __privateAdd(this, _markdown);
          Object.defineProperty(this, "options", {
            enumerable: true,
            value: Object.freeze({
              ...defaultOptions,
              ...opts
            })
          });
          Object.defineProperty(this, "customDirectives", {
            value: Object.seal({
              global: /* @__PURE__ */ Object.create(null),
              local: /* @__PURE__ */ Object.create(null)
            })
          });
          this.themeSet = new _theme_set.default({
            cssNesting: this.options.cssNesting
          });
          this.applyMarkdownItPlugins((() => {
            if (!this.options.markdown) return new _markdownIt.default("commonmark");
            if (typeof this.options.markdown === "object" && typeof this.options.markdown.parse === "function" && typeof this.options.markdown.renderer === "object") return this.options.markdown;
            return new _markdownIt.default(...(0, _wrap_array.wrapArray)(this.options.markdown));
          })());
        }
        /**
         * @type {MarkdownIt}
         */
        get markdown() {
          return __privateGet(this, _markdown);
        }
        set markdown(md) {
          if (__privateGet(this, _markdown) && __privateGet(this, _markdown).marpit) delete __privateGet(this, _markdown).marpit;
          __privateSet(this, _markdown, md);
          if (md) {
            Object.defineProperty(md, "marpit", {
              configurable: true,
              value: this
            });
          }
        }
        /** @private */
        applyMarkdownItPlugins(md) {
          this.markdown = md;
          const slideAnchorCallback = (...args) => {
            const {
              anchor
            } = this.options;
            if (typeof anchor === "function") return anchor(...args);
            if (anchor) return (0, _slide.defaultAnchorCallback)(...args);
            return void 0;
          };
          md.use(_comment.default).use(_parse2.default).use(_slide.default, {
            anchor: slideAnchorCallback
          }).use(_parse.default).use(_apply.default).use(_header_and_footer.default).use(_heading_divider.default).use(_slide_container.default).use(_container.default).use(_inline_svg.default).use(_image.default).use(_background_image.default).use(_sweep.default).use(_assign.default).use(_fragment.default).use(_collect.default);
        }
        /**
         * @typedef {Object} Marpit~RenderResult
         * @property {string|string[]} html Rendered HTML.
         * @property {string} css Rendered CSS.
         * @property {string[][]} comments Parsed HTML comments per slide pages,
         *     excepted YAML for directives. It would be useful for presenter notes.
         */
        /**
         * Render Markdown into HTML and CSS string.
         *
         * @param {string} markdown A Markdown string.
         * @param {Object} [env={}] Environment object for passing to markdown-it.
         * @param {boolean} [env.htmlAsArray=false] Output rendered HTML as array per
         *     slide.
         * @returns {Marpit~RenderResult} An object of rendering result.
         */
        render(markdown, env = {}) {
          return {
            html: this.renderMarkdown(markdown, env),
            css: this.renderStyle(this.lastGlobalDirectives.theme),
            comments: this.lastComments
          };
        }
        /**
         * Render Markdown by using `markdownIt#render`.
         *
         * This method is for internal. You can override this method if you have to
         * render with customized way.
         *
         * @private
         * @param {string} markdown A Markdown string.
         * @param {Object} [env] Environment object for passing to markdown-it.
         * @param {boolean} [env.htmlAsArray=false] Output rendered HTML as array per
         *     slide.
         * @returns {string|string[]} The result string(s) of rendering Markdown.
         */
        renderMarkdown(markdown, env = {}) {
          const tokens = this.markdown.parse(markdown, env);
          if (env.htmlAsArray) {
            return this.lastSlideTokens.map((slideTokens) => this.markdown.renderer.render(slideTokens, this.markdown.options, env));
          }
          return this.markdown.renderer.render(tokens, this.markdown.options, env);
        }
        /**
         * Render style by using `themeSet#pack`.
         *
         * This method is for internal.
         *
         * @private
         * @param {string|undefined} theme Theme name.
         * @returns {string} The result string of rendering style.
         */
        renderStyle(theme) {
          return this.themeSet.pack(theme, this.themeSetPackOptions());
        }
        /** @private */
        themeSetPackOptions() {
          return {
            after: this.lastStyles ? this.lastStyles.join("\n") : void 0,
            containers: [...(0, _wrap_array.wrapArray)(this.options.container), ...(0, _wrap_array.wrapArray)(this.options.slideContainer)],
            containerQuery: this.options.cssContainerQuery,
            inlineSVG: this.inlineSVGOptions,
            printable: this.options.printable
          };
        }
        /**
         * @private
         * @returns {Marpit~InlineSVGOptions} Options for inline SVG.
         */
        get inlineSVGOptions() {
          if (typeof this.options.inlineSVG === "object") {
            return {
              ...defaultInlineSVGOptions,
              ...this.options.inlineSVG
            };
          }
          return {
            ...defaultInlineSVGOptions,
            enabled: !!this.options.inlineSVG
          };
        }
        /**
         * Load plugin either markdown-it or PostCSS into the current Marpit instance.
         *
         * @param {Function} plugin A markdown-it plugin or PostCSS plugin.
         * @param {...*} params Params to pass into markdown-it plugin. (Not used in
         * PostCSS plugin)
         * @returns {Marpit} The called {@link Marpit} instance for chainable.
         */
        use(plugin, ...params) {
          if ("postcss" in plugin && plugin.postcss) {
            this.themeSet.use(plugin(...params));
          } else if ("postcssPlugin" in plugin && plugin.postcssPlugin) {
            this.themeSet.use(plugin);
          } else {
            plugin.call(this.markdown, this.markdown, ...params);
          }
          return this;
        }
      };
      _markdown = new WeakMap();
      var _default = exports.default = Marpit;
    }
  });

  // node_modules/@marp-team/marpit/lib/index.js
  var require_lib2 = __commonJS({
    "node_modules/@marp-team/marpit/lib/index.js"(exports) {
      "use strict";
      Object.defineProperty(exports, "__esModule", {
        value: true
      });
      Object.defineProperty(exports, "Element", {
        enumerable: true,
        get: function() {
          return _element.default;
        }
      });
      Object.defineProperty(exports, "Marpit", {
        enumerable: true,
        get: function() {
          return _marpit.default;
        }
      });
      Object.defineProperty(exports, "Theme", {
        enumerable: true,
        get: function() {
          return _theme.default;
        }
      });
      Object.defineProperty(exports, "ThemeSet", {
        enumerable: true,
        get: function() {
          return _theme_set.default;
        }
      });
      exports.default = void 0;
      var _element = _interopRequireDefault(require_element());
      var _marpit = _interopRequireDefault(require_marpit());
      var _theme = _interopRequireDefault(require_theme());
      var _theme_set = _interopRequireDefault(require_theme_set());
      function _interopRequireDefault(e) {
        return e && e.__esModule ? e : { default: e };
      }
      var _default = exports.default = _marpit.default;
    }
  });

  // giris-marpit.js
  globalThis.Marpit = require_lib2().Marpit;
})();
/*! Bundled license information:

js-yaml/dist/js-yaml.cjs.js:
  (*! js-yaml 5.6.1 https://github.com/nodeca/js-yaml @license MIT *)

cssesc/cssesc.js:
  (*! https://mths.be/cssesc v3.0.0 by @mathias *)

postcss-selector-parser/dist/util/cssesc.js:
  (*!
   * Adapted from cssesc v3.0.0 <https://mths.be/cssesc>
   *
   * Copyright Mathias Bynens <https://mathiasbynens.be/>
   *
   * Permission is hereby granted, free of charge, to any person obtaining
   * a copy of this software and associated documentation files (the
   * "Software"), to deal in the Software without restriction, including
   * without limitation the rights to use, copy, modify, merge, publish,
   * distribute, sublicense, and/or sell copies of the Software, and to
   * permit persons to whom the Software is furnished to do so, subject to
   * the following conditions:
   *
   * The above copyright notice and this permission notice shall be
   * included in all copies or substantial portions of the Software.
   *
   * THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
   * EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
   * MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
   * NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE
   * LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION
   * OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION
   * WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
   *)
*/
