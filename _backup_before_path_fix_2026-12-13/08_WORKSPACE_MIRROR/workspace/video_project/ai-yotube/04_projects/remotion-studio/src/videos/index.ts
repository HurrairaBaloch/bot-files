import { VideoDef } from "../lib";
// <imports>
import { video as hashTable } from "./hash-table";
import { video as bloomFilter } from "./bloom-filter";
import { video as tokenBucket } from "./token-bucket";
import { video as lruCache } from "./lru-cache";
import { video as writeAheadLog } from "./write-ahead-log";
import { video as onePercentBetter } from "./one-percent-better";
import { video as merkleTree } from "./merkle-tree";
import { video as llmQuantization } from "./llm-quantization";
import { video as hyperloglog } from "./hyperloglog";
import { video as speculativeDecoding } from "./speculative-decoding";
import { video as tailLatency } from "./tail-latency";
import { video as kvCache } from "./kv-cache";
import { video as cacheStampede } from "./cache-stampede";
import { video as errorBudget } from "./error-budget";
import { videoUr as whatsappE2eeUr, videoHi as whatsappE2eeHi } from "./whatsapp-e2ee";
import { video as snowflakeId } from "./snowflake-id";
import { video as binarySearchHi, cover as binarySearchCover } from "./binary-search";
import { video as geohash, cover as geohashCover } from "./geohash";
import { video as httpsHandshake, cover as httpsHandshakeCover } from "./https-handshake";
import { video as dnsLookup, cover as dnsLookupCover } from "./dns-lookup";
import { video as zipCompression, cover as zipCompressionCover } from "./zip-compression";
import { video as urlShortener, cover as urlShortenerCover } from "./url-shortener";
import { video as qrCode, cover as qrCodeCover } from "./qr-code";
import { video as passwordHashing, cover as passwordHashingCover } from "./password-hashing";
import { video as gps, cover as gpsCover } from "./gps";
import { video as jpeg, cover as jpegCover } from "./jpeg";
import { video as packetRouting, cover as packetRoutingCover } from "./packet-routing";
import { video as httpCookies, cover as httpCookiesCover } from "./http-cookies";
import { video as wifi, cover as wifiCover } from "./wifi";
import { video as howGitWorks, cover as howGitWorksCover } from "./how-git-works";
import { video as dbIndex, cover as dbIndexCover } from "./db-index";
import { video as loadBalancer, cover as loadBalancerCover } from "./load-balancer";
import { video as cdn, cover as cdnCover } from "./cdn";
import { video as jwtLogin, cover as jwtLoginCover } from "./jwt-login";
import { video as garbageCollection, cover as garbageCollectionCover } from "./garbage-collection";
import { video as browserCaching, cover as browserCachingCover } from "./browser-caching";
import { video as hashMap, cover as hashMapCover } from "./hash-map";
import { video as totpCodes, cover as totpCodesCover } from "./totp-codes";
import { video as tapToPay, cover as tapToPayCover } from "./tap-to-pay";
import { video as bluetooth, cover as bluetoothCover } from "./bluetooth";
// </imports>

export const videos: VideoDef[] = [
  // <registry>
  hashTable,
  bloomFilter,
  tokenBucket,
  lruCache,
  writeAheadLog,
  onePercentBetter,
  merkleTree,
  llmQuantization,
  hyperloglog,
  speculativeDecoding,
  tailLatency,
  kvCache,
  cacheStampede,
  errorBudget,
  whatsappE2eeUr,
  whatsappE2eeHi,
  snowflakeId,
  binarySearchHi,
  binarySearchCover,
  geohash,
  geohashCover,
  httpsHandshake,
  httpsHandshakeCover,
  dnsLookup,
  dnsLookupCover,
  zipCompression,
  zipCompressionCover,
  urlShortener,
  urlShortenerCover,
  qrCode,
  qrCodeCover,
  passwordHashing,
  passwordHashingCover,
  gps,
  gpsCover,
  jpeg,
  jpegCover,
  packetRouting,
  packetRoutingCover,
  httpCookies,
  httpCookiesCover,
  wifi,
  wifiCover,
  howGitWorks,
  howGitWorksCover,
  dbIndex,
  dbIndexCover,
  loadBalancer,
  loadBalancerCover,
  cdn,
  cdnCover,
  jwtLogin,
  jwtLoginCover,
  garbageCollection,
  garbageCollectionCover,
  browserCaching,
  browserCachingCover,
  hashMap,
  hashMapCover,
  totpCodes,
  totpCodesCover,
  tapToPay,
  tapToPayCover,
  bluetooth,
  bluetoothCover,
  // </registry>
];
