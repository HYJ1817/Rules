/**
 * 海信空调 Token 自动抓取
 * 重写规则：^https://gxkt\.juhaolian\.cn/api/device/(command|state) url script-request-header ac-token.js
 */

const TOKEN_KEY = "hisense_ac_token";
const headers = $request.headers;
const token = headers["X-Access-Token"] || headers["x-access-token"];

if (token && token.length > 50) {
    $prefs.setValueForKey(token, TOKEN_KEY);
    
    let expStr = "未知";
    try {
        const parts = token.split(".");
        if (parts.length >= 2) {
            let payload = parts[1];
            payload += "=".repeat(4 - payload.length % 4);
            const data = JSON.parse(atob(payload));
            if (data.exp) {
                expStr = new Date(data.exp * 1000)
                    .toLocaleString("zh-CN", {timeZone: "Asia/Shanghai"});
            }
        }
    } catch(e) {}
    
    $notify("🌡 空调 Token 已更新", `过期: ${expStr}`, "Token 已自动保存");
    console.log(`[AC] Token 已保存 | 过期: ${expStr}`);
}

$done({});
