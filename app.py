
from flask import Flask, render_template_string, request

app = Flask(__name__)

perfumes = [
    {
        "name": "Kilian Angel's Share",
        "type": "گرم، شیرین و دارچینی",
        "season": "پاییز و زمستان",
        "style": "رسمی و خاص",
        "description": "رایحه‌ای گرم با حس دارچین و شیرینی دلنشین."
    },
    {
        "name": "Bleu de Chanel",
        "type": "چوبی، مرکباتی و خنک",
        "season": "چهارفصل",
        "style": "روزمره و رسمی",
        "description": "رایحه‌ای شیک، تمیز و همه‌پسند."
    },
    {
        "name": "Louis Vuitton Imagination",
        "type": "مرکباتی و تمیز",
        "season": "بهار و تابستان",
        "style": "روزمره و لوکس",
        "description": "رایحه‌ای تازه و روشن با حس تمیزی."
    },
    {
        "name": "Stronger With You Intensely",
        "type": "گرم و شیرین",
        "season": "پاییز و زمستان",
        "style": "قرار و مهمانی",
        "description": "رایحه‌ای شیرین و گرم با شخصیت پررنگ."
    },
    {
        "name": "Creed Aventus",
        "type": "میوه‌ای و چوبی",
        "season": "چهارفصل",
        "style": "رسمی و خاص",
        "description": "ترکیبی شیک از حس میوه‌ای و چوبی."
    },
    {
        "name": "Nishane Naxos",
        "type": "عسلی و تنباکویی",
        "season": "پاییز و زمستان",
        "style": "مجلسی",
        "description": "رایحه‌ای گرم و شیرین با شخصیت متفاوت."
    }
]

HTML = """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VIOLET SCENT</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;600;800&display=swap');
*{box-sizing:border-box}
body{
margin:0;background:#090710;color:#fff;
font-family:'Vazirmatn',sans-serif;
}
header{
padding:22px 8%;display:flex;justify-content:space-between;
align-items:center;border-bottom:1px solid #282039;
background:#100c19;
}
.logo{font-size:23px;font-weight:800;color:#b78aff;letter-spacing:2px}
nav a{color:#ddd;text-decoration:none;margin:0 10px;font-size:13px}
.hero{
padding:90px 8%;text-align:center;
background:radial-gradient(ellipse at center,#352052 0%,#100b1b 48%,#090710 80%);
}
.hero h1{font-size:42px;margin:0;color:#d3b4ff}
.hero p{color:#c5bbd2;line-height:2}
.btn{
display:inline-block;background:#9c61e9;color:white;
padding:13px 28px;border-radius:9px;
text-decoration:none;margin-top:18px;font-weight:bold;
}
.section{padding:45px 8%}
.section h2{color:#cba7ff;margin-bottom:25px}
.grid{
display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));
gap:20px;
}
.card{
background:linear-gradient(145deg,#1d1729,#110e18);
border:1px solid #38264e;border-radius:16px;
padding:22px;transition:.3s;
}
.card:hover{transform:translateY(-5px);border-color:#a66bfa}
.card h3{color:#d5b5ff}
.tag{
display:inline-block;background:#342044;color:#d6b7ff;
padding:5px 10px;border-radius:20px;font-size:12px;margin:4px;
}
.card p{color:#bbb;line-height:1.9;font-size:14px}
form{
background:#171120;border:1px solid #38264e;
padding:25px;border-radius:15px;max-width:550px;
}
input,select{
width:100%;padding:13px;margin:9px 0;
border-radius:8px;border:1px solid #48365b;
background:#0d0a13;color:white;font-family:inherit;
}
button{
width:100%;padding:13px;border:0;border-radius:8px;
background:#9457dc;color:white;font-family:inherit;
font-weight:bold;font-size:15px;margin-top:12px;
}
.result{color:#d5b5ff;margin-top:20px;line-height:2}
footer{
text-align:center;padding:30px;color:#8e829b;
border-top:1px solid #292036;font-size:13px;
}
@media(max-width:600px){
.hero h1{font-size:30px}
header{padding:18px 5%}
nav a{margin:0 4px;font-size:11px}
}
</style>
</head>
<body>

<header>
<div class="logo">VIOLET SCENT</div>
<nav>
<a href="/">خانه</a>
<a href="#perfumes">عطرها</a>
<a href="#finder">انتخاب عطر</a>
</nav>
</header>

<section class="hero">
<h1>دنیای رایحه‌های خاص</h1>
<p>
عطر مناسب شخصیتت رو پیدا کن.<br>
راهنمای هوشمند انتخاب و شناخت عطر
</p>
<a class="btn" href="#finder">عطر مناسب من</a>
</section>

<section class="section" id="perfumes">
<h2>عطرهای پیشنهادی</h2>
<div class="grid">
{% for p in perfumes %}
<div class="card">
<h3>{{p.name}}</h3>
<span class="tag">{{p.type}}</span>
<span class="tag">{{p.season}}</span>
<p>{{p.description}}</p>
<p>مناسب برای: {{p.style}}</p>
</div>
{% endfor %}
</div>
</section>

<section class="section" id="finder">
<h2>عطر مناسب خودت رو پیدا کن</h2>
<form method="POST">
<label>چه نوع رایحه‌ای دوست داری؟</label>
<select name="type">
<option value="گرم">گرم و شیرین</option>
<option value="خنک">خنک و مرکباتی</option>
<option value="چوبی">چوبی و تلخ</option>
<option value="عسلی">عسلی و شیرین</option>
</select>

<label>برای چه فصلی می‌خوای؟</label>
<select name="season">
<option>پاییز و زمستان</option>
<option>بهار و تابستان</option>
<option>چهارفصل</option>
</select>

<label>برای چه موقعیتی؟</label>
<select name="style">
<option>روزمره</option>
<option>رسمی</option>
<option>قرار و مهمانی</option>
<option>مجلسی</option>
</select>

<button type="submit">پیشنهاد عطر به من</button>
{% if results is not none %}
<div class="result">
<h3>پیشنهادهای VIOLET SCENT</h3>
{% if results %}
{% for p in results %}
<p>✦ {{p.name}} - {{p.description}}</p>
{% endfor %}
{% else %}
<p>برای این ترکیب پیشنهاد دقیقی پیدا نشد. انتخاب دیگری امتحان کن.</p>
{% endif %}
</div>
{% endif %}
</form>
</section>

<footer>
VIOLET SCENT © 2026<br>
Discover Your Signature Scent
</footer>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    results = None
    if request.method == "POST":
        scent = request.form.get("type")
        season = request.form.get("season")
        style = request.form.get("style")

        keywords = {
            "گرم": ["گرم", "شیرین", "دارچینی", "عسلی"],
            "خنک": ["خنک", "مرکباتی", "تمیز"],
            "چوبی": ["چوبی", "تلخ"],
            "عسلی": ["عسلی", "شیرین"]
        }

        results = [
            p for p in perfumes
            if any(k in p["type"] for k in keywords[scent])
            and (season in p["season"] or p["season"] == "چهارفصل")
        ]

    return render_template_string(
        HTML, perfumes=perfumes, results=results
    )

if __name__ == "__main__":
    app.run()
  
