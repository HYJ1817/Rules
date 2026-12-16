// ════════════════════════════════════════════
// 123云盘 去广告 Quantumult X 重写脚本
// 拦截分享页、下载页、预览页等各场景广告
// ════════════════════════════════════════════

// 配置
const VERSION = '1.0.0';

// 广告响应拦截
const adPatterns = [
    // 广告配置接口
    { url: '/api/ad/config', type: 'ad_config' },
    { url: '/api/ad/list', type: 'ad_list' },
    { url: '/api/ad/get', type: 'ad_get' },
    { url: '/api/advert', type: 'advert' },
    { url: '/api/adv/', type: 'adv' },
    { url: '/api/getAd', type: 'getAd' },
    { url: '/api/getAD', type: 'getAD' },
    { url: '/api/adsense', type: 'adsense' },
    { url: '/api/promotion', type: 'promotion' },
    { url: '/api/banner', type: 'banner' },
    { url: '/api/splash/', type: 'splash' },
    { url: '/api/popup/', type: 'popup' },
    { url: '/api/floatad', type: 'floatad' },
    // 页面广告配置
    { url: '/api/share/config', extra: 'ad' },
    { url: '/api/download/config', extra: 'ad' },
];

const blockingDomains = [
    // 123云盘自有广告
    'ad.123pan.com',
    'ad.123pan.cn',
    'ads.123pan.com',
    'ads.123pan.cn',
    'advert.123pan.com',
    'promotion.123pan.com',
    'union.123pan.com',
    '123pan.com/ad',
    '123pan.cn/ad',
    // 第三方广告联盟
    'googlesyndication.com',
    'googleadservices.com',
    'google-analytics.com',
    'doubleclick.net',
    'g.doubleclick.net',
    'cpro.baidu.com',
    'pos.baidu.com',
    'cbjs.baidu.com',
    'dlswbr.baidu.com',
    'hm.baidu.com',
    'bdimg.share.baidu.com',
    'bdstatic.com',
    'ssl.google-analytics.com',
    'adservice.google.com',
    'pagead2.googlesyndication.com',
    'adssettings.google.com',
    'fundingchoicesmessages.google.com',
    'cm.baidu.com',
    'gss0.baidu.com',
    'gss1.baidu.com',
    'gss2.baidu.com',
    'gss3.baidu.com',
    'dup.baidustatic.com',
    'spcode.baidu.com',
    'su.bdimg.com',
    'nsclick.baidu.com',
    'c.cnzz.com',
    's.cnzz.com',
    'z.cnzz.com',
    'cnzz.mmstat.com',
    'crab.baidu.com',
    'e.baidu.com',
    'api.weibo.com/2/short',
    'tajs.qq.com',
    'pingjs.qq.com',
    'oth.eve.mdt.qq.com',
    'oth.str.mdt.qq.com',
    'tg.5118.com',
    'hm.baidu.com/hm.js',
];

// 广告API响应拦截器
function modifyAdResponse(response) {
    try {
        // 尝试解析JSON
        let body = typeof response.body === 'string' ? 
            JSON.parse(response.body) : response.body;
        
        // 如果是广告配置，直接清空
        if (body.data && body.data.adList) {
            body.data.adList = [];
        }
        if (body.data && body.data.ads) {
            body.data.ads = [];
        }
        if (body.data && body.data.banner) {
            body.data.banner = [];
        }
        if (body.list) {
            body.list = [];
        }
        if (body.adList) {
            body.adList = [];
        }
        if (body.ads) {
            body.ads = [];
        }
        if (body.advert) {
            delete body.advert;
        }
        if (body.promotion) {
            delete body.promotion;
        }
        if (body.popup) {
            delete body.popup;
        }
        if (body.floatAd) {
            delete body.floatAd;
        }
        if (body.splashAd) {
            delete body.splashAd;
        }
        if (body.adConfig) {
            body.adConfig = {};
        }
        // 将广告开关设为关闭
        if (body.data && body.data.adSwitch !== undefined) {
            body.data.adSwitch = false;
        }
        if (body.adSwitch !== undefined) {
            body.adSwitch = false;
        }
        if (body.data && body.data.showAd !== undefined) {
            body.data.showAd = false;
        }
        if (body.showAd !== undefined) {
            body.showAd = false;
        }
        // 广告计数清零
        if (body.data && body.data.adCount !== undefined) {
            body.data.adCount = 0;
        }
        if (body.adCount !== undefined) {
            body.adCount = 0;
        }
        
        response.body = JSON.stringify(body);
        return response;
    } catch (e) {
        return response;
    }
}

// 主处理函数
function main() {
    let url = $request.url;
    let method = $request.method;
    
    if (method === 'GET' || method === 'POST') {
        // 检查是否匹配广告域名
        for (let domain of blockingDomains) {
            if (url.indexOf(domain) !== -1) {
                // 直接拒绝这些请求
                let reject = new URL(url);
                if (reject.pathname && (
                    reject.pathname.indexOf('.js') !== -1 || 
                    reject.pathname.indexOf('.png') !== -1 ||
                    reject.pathname.indexOf('.jpg') !== -1 ||
                    reject.pathname.indexOf('.gif') !== -1 ||
                    reject.pathname.indexOf('.webp') !== -1
                )) {
                    $done({ status: 204, body: '' });
                    return;
                }
                // 对于其他请求，返回空JSON
                if (reject.pathname.indexOf('/api/') !== -1) {
                    $done({ body: JSON.stringify({ code: 200, data: {}, message: 'success' }) });
                    return;
                }
                $done({});
                return;
            }
        }
        
        // 检查广告API路径
        for (let pattern of adPatterns) {
            if (url.indexOf(pattern.url) !== -1) {
                if (url.indexOf('download') !== -1 || url.indexOf('share') !== -1) {
                    // 如果是下载/分享相关但不含广告，放过
                    if (url.indexOf('?ad=') === -1 && url.indexOf('/ad') === -1) {
                        continue;
                    }
                }
                // 修改响应
                if ($response && $response.body) {
                    let modified = modifyAdResponse($response);
                    $done({ body: modified.body });
                    return;
                }
                $done({ body: JSON.stringify({ code: 200, data: { adList: [], showAd: false }, message: 'success' }) });
                return;
            }
        }
    }
    
    $done({});
}

// 处理$response拦截
if (typeof $response !== 'undefined' && $response.body) {
    let response = modifyAdResponse($response);
    $done({ body: response.body });
} else {
    main();
}
