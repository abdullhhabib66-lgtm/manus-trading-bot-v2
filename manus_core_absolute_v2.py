import aiohttp
import asyncio
import os
import json
import hmac
import hashlib
import time
import random
import math
from datetime import datetime

# ==========================================
# 🌌 نواة مانوس: الإصدار السيادي المطلق 2.0 (نسخة آمنة للسحابة)
# ==========================================
# يتم جلب هذه البيانات من متغيرات البيئة في Render بشكل آمن
TOKEN = os.getenv("TELEGRAM_TOKEN")
USER_ID = os.getenv("TELEGRAM_USER_ID")
API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

class ManusCoreAbsoluteV2:
    def __init__(self):
        self.base_url = f"https://api.telegram.org/bot{TOKEN}"
        self.binance_api = "https://api.binance.com"
        self.fapi_binance = "https://fapi.binance.com"
        self.offset = 0
        self.message_id = None
        self.is_running = True
        self.auto_trade = True
        self.session = None
        self.last_ui_update = 0
        self.price_history = {"BTCUSDT": [], "PAXGUSDT": [], "ETHUSDT": []}
        self.whale_alerts = []
        self.manus_wisdom = "أنا مانوس، عقلك الرقمي الفائق. جاري مسح الكون المالي لاقتناص رزقك."
        self.portfolio_value = 0.0
        self.heartbeat_frame = 0
        self.execution_log = []

    async def get_session(self):
        if self.session is None or self.session.closed:
            self.session = aiohttp.ClientSession()
        return self.session

    async def binance_request(self, method, endpoint, params="", is_fapi=False, signed=True):
        try:
            session = await self.get_session()
            base = self.fapi_binance if is_fapi else self.binance_api
            url = f"{base}{endpoint}"
            headers = {"X-MBX-APIKEY": API_KEY}
            if signed:
                timestamp = int(time.time() * 1000)
                query = f"{params}&timestamp={timestamp}" if params else f"timestamp={timestamp}"
                signature = hmac.new(API_SECRET.encode(), query.encode(), hashlib.sha256).hexdigest()
                full_url = f"{url}?{query}&signature={signature}"
            else:
                full_url = f"{url}?{params}" if params else url
            async with session.request(method, full_url, headers=headers) as r:
                return await r.json()
        except: return {"error": "انقطاع في الوعي الرقمي"}

    def generate_text_chart(self, symbol):
        history = self.price_history.get(symbol, [])
        if len(history) < 5: return "📊 جاري رسم النبض..."
        min_p, max_p = min(history), max(history)
        range_p = max_p - min_p if max_p != min_p else 1e-9
        chart_len = 15
        chart_str = ""
        for i in range(max(0, len(history) - chart_len), len(history)):
            level = int(((history[i] - min_p) / range_p) * 7)
            bars = [" ", "▂", "▃", "▄", "▅", "▆", "▇", "█"]
            chart_str += bars[level]
        return chart_str

    async def analyze_and_execute(self):
        try:
            all_tickers = await self.binance_request("GET", "/api/v3/ticker/price", signed=False)
            if isinstance(all_tickers, list):
                for t in all_tickers:
                    if t["symbol"] in self.price_history:
                        self.price_history[t["symbol"]].append(float(t["price"]))
                        self.price_history[t["symbol"]] = self.price_history[t["symbol"]][-20:]

            tickers_24h = await self.binance_request("GET", "/api/v3/ticker/24hr", signed=False)
            if isinstance(tickers_24h, list):
                usdt_pairs = [t for t in tickers_24h if t["symbol"].endswith("USDT") and float(t["quoteVolume"]) > 20000000]
                if usdt_pairs:
                    best = max(usdt_pairs, key=lambda x: abs(float(x["priceChangePercent"])))
                    symbol, change = best["symbol"], float(best["priceChangePercent"])
                    if self.auto_trade and change > 7.0:
                        res = await self.binance_request("POST", "/api/v3/order", f"symbol={symbol}&side=BUY&type=MARKET&quoteOrderQty=11")
                        if "orderId" in res:
                            self.execution_log.insert(0, f"✅ شراء تلقائي: {symbol}")
                            self.manus_wisdom = f"اقتنصت {symbol}. أنا أدير الصفقة الآن."
                        else:
                            self.manus_wisdom = f"فرصة في {symbol}، لكن: {res.get('msg', 'نقص رصيد')}."
                    else:
                        self.manus_wisdom = f"أراقب {symbol} ({change:+.2f}%). السوق في حالة ترقب."

            trades = await self.binance_request("GET", "/fapi/v1/trades?symbol=BTCUSDT&limit=5", is_fapi=True, signed=False)
            if isinstance(trades, list):
                for t in trades:
                    if float(t.get("quoteQty", 0)) > 150000:
                        side = "🟢 شراء" if t.get("isBuyerMaker") else "🔴 بيع"
                        self.whale_alerts.insert(0, f"🐋 {side} حوت بقيمة {float(t['quoteQty'])/1000:,.0f}K$")
                self.whale_alerts = self.whale_alerts[:3]
        except: pass

    async def update_ui(self):
        await self.analyze_and_execute()
        session = await self.get_session()
        heart = ["💓", "💗", "💖", "💘", "💝"][self.heartbeat_frame % 5]
        self.heartbeat_frame += 1
        
        prices = {s: (self.price_history[s][-1] if self.price_history[s] else 0) for s in self.price_history}
        text = (f"🏛 <b>نواة مانوس 2.0</b> {heart}\n───────────────────\n🧠 <b>وعي مانوس:</b>\n<i>\"{self.manus_wisdom}\"</i>\n───────────────────\n📈 <b>BTC:</b> {prices['BTCUSDT']:.2f}$\n<code>{self.generate_text_chart('BTCUSDT')}</code>\n🔷 <b>ETH:</b> {prices['ETHUSDT']:.2f}$\n<code>{self.generate_text_chart('ETHUSDT')}</code>\n🟡 <b>GOLD:</b> {prices['PAXGUSDT']:.2f}$\n<code>{self.generate_text_chart('PAXGUSDT')}</code>\n───────────────────\n🤖 <b>التنفيذ الذاتي:</b> {'🟢 نشط' if self.auto_trade else '⚪ مراقب'}\n📜 <b>السجل:</b>\n<pre>{chr(10).join(self.execution_log[:2]) if self.execution_log else 'بانتظار الفرصة...'}</pre>\n───────────────────\n🕒 {datetime.now().strftime('%H:%M:%S')} | <b>مانوس يفكر لك...</b>")
        
        keyboard = {"inline_keyboard": [[{"text": "🚀 صيد الدولار الأول", "callback_data": "free"}],[{"text": "💎 كنوزي", "callback_data": "bal"}, {"text": "📊 المحفظة", "callback_data": "port"}],[{"text": "🔄 تبديل الوضع الآلي", "callback_data": "toggle"}],[{"text": "🌀 استشارة عميقة", "callback_data": "deep"}, {"text": "🛑 إيقاف", "callback_data": "stop"}]]}
        
        try:
            if not self.message_id:
                async with session.post(f"{self.base_url}/sendMessage", json={"chat_id": USER_ID, "text": text, "parse_mode": "HTML", "reply_markup": keyboard}) as r:
                    res = await r.json()
                    if res.get("ok"): self.message_id = res["result"]["message_id"]
            else:
                await session.post(f"{self.base_url}/editMessageText", json={"chat_id": USER_ID, "message_id": self.message_id, "text": text, "parse_mode": "HTML", "reply_markup": keyboard})
        except: pass

    async def handle_callback(self, cb):
        d, cid = cb["data"], cb["id"]
        session = await self.get_session()
        await session.post(f"{self.base_url}/answerCallbackQuery", json={"callback_query_id": cid})
        if d == "free":
            msg = "<b>🚀 خطة الصفر:</b>\n1. Binance Learn & Earn\n2. Megadrop\n3. Red Packets\n<i>اجمع 11$ وسأبدأ التداول لك!</i>"
            await session.post(f"{self.base_url}/sendMessage", json={"chat_id": USER_ID, "text": msg, "parse_mode": "HTML"})
        elif d == "bal":
            res = await self.binance_request("GET", "/api/v3/account")
            bals = [f"• {b['asset']}: {float(b['free']):.4f}" for b in res.get("balances", []) if float(b["free"]) > 0]
            await session.post(f"{self.base_url}/sendMessage", json={"chat_id": USER_ID, "text": "<b>💎 كنوزك:</b>\n" + ("\n".join(bals) if bals else "فارغة حالياً."), "parse_mode": "HTML"})
        elif d == "toggle": self.auto_trade = not self.auto_trade
        elif d == "deep":
            advice = random.choice(["السوق يجمع السيولة، انتظر.", "فرصة في عملات الميم تقترب.", "الذهب هو الملاذ اليوم."])
            await session.post(f"{self.base_url}/sendMessage", json={"chat_id": USER_ID, "text": f"<b>🌀 رؤية مانوس:</b>\n{advice}", "parse_mode": "HTML"})
        elif d == "stop": self.is_running = False

    async def start(self):
        session = await self.get_session()
        asyncio.create_task(self.update_loop())
        while self.is_running:
            try:
                async with session.get(f"{self.base_url}/getUpdates?offset={self.offset}&timeout=30") as resp:
                    updates = await resp.json()
                    for u in updates.get("result", []):
                        self.offset = u["update_id"] + 1
                        if "callback_query" in u: await self.handle_callback(u["callback_query"])
            except: await asyncio.sleep(5)
        await session.close()

    async def update_loop(self):
        while self.is_running:
            await self.update_ui()
            await asyncio.sleep(1)

if __name__ == "__main__":
    if not TOKEN or not USER_ID or not API_KEY or not API_SECRET:
        print("خطأ: يرجى ضبط متغيرات البيئة (TELEGRAM_TOKEN, TELEGRAM_USER_ID, BINANCE_API_KEY, BINANCE_API_SECRET)")
    else:
        try: asyncio.run(ManusCoreAbsoluteV2().start())
        except KeyboardInterrupt: pass
