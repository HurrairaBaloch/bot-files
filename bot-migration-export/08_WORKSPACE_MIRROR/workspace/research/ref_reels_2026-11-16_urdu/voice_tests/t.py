import asyncio, edge_tts, json
tests = {
 "asad_latin": ("ur-PK-AsadNeural", "آپ کا ہر message، WhatsApp کے server سے گزرتا ہے۔ پھر بھی WhatsApp خود اسے پڑھ نہیں سکتا۔ کیوں؟ ہر فون دو keys بناتا ہے: ایک public key، اور ایک private key، جو کبھی فون سے باہر نہیں جاتی۔"),
 "asad_nast": ("ur-PK-AsadNeural", "آپ کا ہر میسج، واٹس ایپ کے سرور سے گزرتا ہے۔ پھر بھی واٹس ایپ خود اسے پڑھ نہیں سکتا۔ کیوں؟ ہر فون دو کیز بناتا ہے: ایک پبلک کی، اور ایک پرائیویٹ کی، جو کبھی فون سے باہر نہیں جاتی۔"),
 "salman_latin": ("ur-IN-SalmanNeural", "آپ کا ہر message، WhatsApp کے server سے گزرتا ہے۔ پھر بھی WhatsApp خود اسے پڑھ نہیں سکتا۔ کیوں؟ ہر فون دو keys بناتا ہے: ایک public key، اور ایک private key، جو کبھی فون سے باہر نہیں جاتی۔"),
 "madhur_latin": ("hi-IN-MadhurNeural", "आपका हर message, WhatsApp के server से गुज़रता है। फिर भी WhatsApp ख़ुद उसे पढ़ नहीं सकता। क्यों? हर फ़ोन दो keys बनाता है: एक public key, और एक private key, जो कभी फ़ोन से बाहर नहीं जाती।"),
 "madhur_deva": ("hi-IN-MadhurNeural", "आपका हर मैसेज, व्हाट्सऐप के सर्वर से गुज़रता है। फिर भी व्हाट्सऐप ख़ुद उसे पढ़ नहीं सकता। क्यों? हर फ़ोन दो कीज़ बनाता है: एक पब्लिक की, और एक प्राइवेट की, जो कभी फ़ोन से बाहर नहीं जाती।"),
 "andrewml_deva": ("en-US-AndrewMultilingualNeural", "आपका हर message, WhatsApp के server से गुज़रता है। फिर भी WhatsApp ख़ुद उसे पढ़ नहीं सकता। क्यों? हर फ़ोन दो keys बनाता है: एक public key, और एक private key, जो कभी फ़ोन से बाहर नहीं जाती।"),
}
async def main():
    for k,(v,t) in tests.items():
        c = edge_tts.Communicate(t, v, rate="+8%", boundary="WordBoundary")
        wb=[]
        with open(k+".mp3","wb") as f:
            async for ch in c.stream():
                if ch["type"]=="audio": f.write(ch["data"])
                elif ch["type"]=="WordBoundary": wb.append((round(ch["offset"]/1e7,2), ch["text"]))
        print(k, len(wb), wb[:40], flush=True)
asyncio.run(main())
