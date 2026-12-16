// 123云盘 会员伪造 + 去广告
// 适用于 QX script-response-body
// 目标域名: api.123278.com

var body = $response.body;
var json;
try { json = JSON.parse(body); } catch(e) { $done(body); return; }

var url = $request.url;
var d = json.data || {};
json.data = d;

// === 会员伪造 ===
d.Vip = true;
d.IsVip = true;
d.IsSVip = true;
d.VipLevel = 3;
d.VipType = 3;
d.memberLevel = 3;
d.IsShowAdvertisement = false;
d.VipExpire = "永久有效";
d.endTime = 4102444799;

// === VipDetail ===
if (!d.UserVipDetail || typeof d.UserVipDetail !== "object") d.UserVipDetail = {};
d.UserVipDetail.VipCode = 3;
d.UserVipDetail.VipLevel = 3;
d.UserVipDetail.IsShowAdvertisement = false;

// === 权益列表 ===
d.UserVipDetailInfos = [
  { VipDesc: "SVIP会员：", TimeDesc: "2099.12.31 23:59:59 到期", IsUse: true, endTime: 4102444799, EndTime: 4102444799, StartTime: 1638288000 }
];
d.UserVipDetail.UserVipDetailInfos = d.UserVipDetailInfos;
d.UserPermanentVIPDetailInfos = [
  { VipDesc: "长期VIP会员：", TimeDesc: "永久有效", IsUse: true }
];

// === 递归清洗广告字段 ===
function cleanAd(o) {
  if (!o || typeof o !== "object") return;
  if (Array.isArray(o)) { for (var i = 0; i < o.length; i++) cleanAd(o[i]); return; }
  var keys = Object.keys(o);
  for (var i = 0; i < keys.length; i++) {
    var k = keys[i];
    if (/^(adList|advertisementList|bannerList|popupList|promotionList|activityList)$/i.test(k)) o[k] = [];
    if (k === "IsShowAdvertisement" || k === "showAd" || k === "hasAd") o[k] = false;
    if (/^(BackendImgUrl|backgroundImgUrl|backgroundUrl)$/i.test(k)) o[k] = "";
    if (typeof o[k] === "object") cleanAd(o[k]);
  }
}
cleanAd(d);

// === 虚假回包 ===
if (url.indexOf("user/report/info") !== -1) {
  json = { code: 0, message: "ok", data: { vipType: 3, vipSub: 0, developSub: 0, packType: [0] } };
}
if (url.indexOf("transfer/metrics/whether/report") !== -1 || url.indexOf("api/metrics/up") !== -1 || url.indexOf("api/video/metrics") !== -1) {
  json = { code: 0, message: "success", data: { status: true } };
}

$done(JSON.stringify(json));
