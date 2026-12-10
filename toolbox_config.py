STORY_CATEGORIES = [
    {"id": "horror", "name": "👻 ভৌতিক ও অলৌকিক গল্প"},
    {"id": "detective", "name": "🕵️ গোয়েন্দা ও রহস্য ভেদ"},
    {"id": "romantic", "name": "❤️ রোমান্টিক ও ভালোবাসার গল্প"},
    {"id": "thriller", "name": "🔪 ক্রাইম ও সাসপেন্স থ্রিলার"},
    {"id": "scifi", "name": "🚀 সায়েন্স ফিকশন ও মহাকাশ"},
    {"id": "motivation", "name": "🔥 জীবনমুখী ও মোটিভেশনাল"},
    {"id": "family", "name": "🏡 পারিবারিক ও সামাজিক ড্রামা"},
    {"id": "historical", "name": "🏛️ ঐতিহাসিক ও রাজকীয় কাহিনী"},
    {"id": "mythology", "name": "🔱 পৌরাণিক ও লোককথা"},
    {"id": "comedy", "name": "😂 হাস্যরসাত্মক ও কমেডি নাটক"},
    {"id": "fairytale", "name": "🧚 রূপকথা ও ছোটদের গল্প"},
    {"id": "fm_drama", "name": "📻 পূর্ণাঙ্গ এফএম রেডিও নাটক"},
    {"id": "cinema_script", "name": "🎬 সিনেমার দৃশ্য ও সংলাপ স্ক্রিপ্ট"},
    {"id": "poetry", "name": "📜 আবেগী কবিতা ও আবৃত্তি"},
    {"id": "biography", "name": "🌟 সফল মানুষদের জীবনী"}
]

BGM_LIBRARY = [
    {"id": "horror_drone", "name": "👻 ভৌতিক ও সাসপেন্স ড্রোন", "cmd": "aevalsrc=0.05*sin(2*PI*55*t)+0.03*sin(2*PI*58*t):s=24000"},
    {"id": "rain_night", "name": "🌧️ বৃষ্টির শব্দ ও রাতের আবহ", "cmd": "anoisesrc=c=pink:r=24000:a=0.035"},
    {"id": "romantic_soft", "name": "🎹 রোমান্টিক ও কোমল সুর", "cmd": "aevalsrc=0.03*sin(2*PI*261.6*t)+0.02*sin(2*PI*329.6*t)+0.02*sin(2*PI*392.0*t):s=24000"},
    {"id": "thriller_pulse", "name": "💓 সাসপেন্স হার্টবিট ও টেনশন", "cmd": "aevalsrc=0.05*sin(2*PI*65*t)*abs(sin(2*PI*1.2*t)):s=24000"},
    {"id": "flute_calm", "name": "🪈 শান্ত ও আধ্যাত্মিক বাঁশির আবহ", "cmd": "aevalsrc=0.03*sin(2*PI*440*t)+0.02*sin(2*PI*554.37*t):s=24000"},
    {"id": "scifi_space", "name": "🛸 সায়েন্স ফিকশন মহাকাশ আবহ", "cmd": "aevalsrc=0.04*sin(2*PI*110*t)+0.03*sin(2*PI*113*t):s=24000"},
    {"id": "wind_storm", "name": "🌪️ ঝোড়ো হাওয়া ও মরুভূমি", "cmd": "anoisesrc=c=brown:r=24000:a=0.05"},
    {"id": "fm_radio", "name": "📻 এফএম রেডিও স্টুডিও টোন", "cmd": "aevalsrc=0.02*sin(2*PI*196*t)+0.02*sin(2*PI*293.66*t):s=24000"},
    {"id": "none", "name": "🔇 মিউজিক ছাড়া (শুধু পরিষ্কার কণ্ঠ)", "cmd": ""}
]

VOICE_ARCHETYPES = {
    "female_1": {"label": "তরুণী ১ (মিষ্টি ও স্পষ্ট)", "tld": "co.in",  "af": "asetrate=24000*1.06,aresample=24000,atempo=1.02"},
    "female_2": {"label": "তরুণী ২ (কোমল ও প্রাণবন্ত)", "tld": "com",    "af": "asetrate=24000*1.12,aresample=24000,atempo=1.04"},
    "female_3": {"label": "নারী ৩ (শান্ত ও গম্ভীর)", "tld": "com.bd", "af": "asetrate=24000*0.98,aresample=24000,atempo=0.98"},
    "female_4": {"label": "কিশোরী / চঞ্চল মেয়ে", "tld": "co.uk",  "af": "asetrate=24000*1.16,aresample=24000,atempo=1.05"},
    "male_1":   {"label": "তরুণ / নায়ক (স্পষ্ট কণ্ঠ)", "tld": "ca",     "af": "asetrate=24000*0.86,aresample=24000,atempo=1.06"},
    "male_2":   {"label": "পুরুষ ২ (দৃঢ় ও গম্ভীর)", "tld": "com.au", "af": "asetrate=24000*0.82,aresample=24000,atempo=1.02"},
    "old_man":  {"label": "বৃদ্ধ / দাদু (ভারী ও ধীর)", "tld": "co.in",  "af": "asetrate=24000*0.78,aresample=24000,atempo=0.92,lowpass=f=3000"},
    "old_woman":{"label": "বৃদ্ধা / ঠাকুমা", "tld": "com.bd", "af": "asetrate=24000*0.92,aresample=24000,atempo=0.92,lowpass=f=3200"},
    "child":    {"label": "বাচ্চা / শিশু", "tld": "com",    "af": "asetrate=24000*1.22,aresample=24000,atempo=1.05"},
    "villain":  {"label": "রহস্যময় / ভিলেন (ইকো)", "tld": "co.uk",  "af": "asetrate=24000*0.76,aresample=24000,atempo=0.94,aecho=0.8:0.88:35:0.25"}
}
