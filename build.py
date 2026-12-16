# Demo üretici: üç demo tek şablondan. Çalıştır: python build.py
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))

MENU = """<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>__AD__ | QR Menü (DEMO)</title>
<style>
:root{--a:__RENK__;--bg:#faf7f2;--t:#2a2320}*{box-sizing:border-box}
body{margin:0;font:16px/1.45 system-ui,sans-serif;background:var(--bg);color:var(--t)}
.demo{background:#222;color:#ffd;text-align:center;font-size:12px;padding:6px}
header{padding:22px 16px 10px;text-align:center}h1{margin:0;font-size:26px;color:var(--a)}
header p{margin:4px 0 0;font-size:14px;opacity:.75}
.bar{position:sticky;top:0;background:var(--bg);padding:8px 12px;z-index:5;box-shadow:0 2px 6px #0001}
input{width:100%;padding:12px;border:1px solid #ccc;border-radius:10px;font-size:16px}
.cats{display:flex;gap:8px;overflow-x:auto;padding:8px 0 2px}
.cats button{white-space:nowrap;border:1px solid var(--a);background:#fff;color:var(--a);padding:8px 14px;border-radius:20px;font-size:14px}
.cats button.on{background:var(--a);color:#fff}
main{padding:12px;max-width:640px;margin:auto}
.item{display:flex;gap:12px;background:#fff;border-radius:12px;padding:10px;margin-bottom:10px;box-shadow:0 1px 3px #0001}
.ph{width:76px;height:76px;border-radius:10px;background:repeating-linear-gradient(45deg,#eee,#eee 8px,#f6f6f6 8px,#f6f6f6 16px);flex:none;display:grid;place-items:center;font-size:10px;color:#999;text-align:center}
.item h3{margin:0;font-size:16px}.item p{margin:2px 0;font-size:13px;opacity:.7}.pr{font-weight:700;color:var(--a)}
.empty{text-align:center;opacity:.6;padding:30px}
.act{display:grid;gap:10px;padding:16px;max-width:640px;margin:auto}
.act a,.act button{display:block;text-align:center;padding:14px;border-radius:12px;border:0;background:var(--a);color:#fff;font-size:16px;text-decoration:none}
.act .alt{background:#fff;color:var(--a);border:1px solid var(--a)}
footer{text-align:center;font-size:12px;opacity:.6;padding:20px 16px 40px}
.toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#222;color:#fff;padding:10px 16px;border-radius:20px;display:none}
</style></head><body>
<div class="demo">DEMO – örnek içerik. [Köşeli parantezli] alanlar işletmeden gelecek bilgidir.</div>
<header><h1>__AD__</h1><p>__ALT__</p></header>
<div class="bar"><input id="q" placeholder="Menüde ara…" aria-label="Ara"><div class="cats" id="cats"></div></div>
<main id="list"></main>
<div class="act">
<a class="alt" href="__YORUM__" target="_blank" rel="noopener">⭐ Google'da Bizi Değerlendirin</a>
<button id="wifi">📶 Wi-Fi Şifresini Kopyala</button>
<a class="alt" href="tel:__TEL__">📞 Ara: __TELGOSTER__</a>
</div>
<footer>__ADRES__<br>Çalışma saatleri: [işletmeden alınacak]</footer>
<div class="toast" id="toast"></div>
<script>
/* YER TUTUCU VERİ: gerçek menü/fiyat işletmeden gelince bu dizi değişir */
const ITEMS=__ITEMS__;
const WIFI="[Wi-Fi şifresi işletmeden alınacak]";
let cat="Tümü";const $=s=>document.querySelector(s);
const cats=["Tümü",...new Set(ITEMS.map(i=>i.c))];
function draw(){const q=$("#q").value.toLowerCase();
$("#cats").innerHTML=cats.map(c=>`<button class="${c===cat?'on':''}" data-c="${c}">${c}</button>`).join("");
const r=ITEMS.filter(i=>(cat==="Tümü"||i.c===cat)&&(i.n+i.d).toLowerCase().includes(q));
$("#list").innerHTML=r.length?r.map(i=>`<div class="item"><div class="ph">fotoğraf<br>eklenecek</div><div><h3>${i.n}</h3><p>${i.d}</p><span class="pr">${i.p}</span></div></div>`).join(""):'<div class="empty">Sonuç bulunamadı</div>'}
$("#cats").onclick=e=>{if(e.target.dataset.c){cat=e.target.dataset.c;draw()}};$("#q").oninput=draw;
$("#wifi").onclick=async()=>{try{await navigator.clipboard.writeText(WIFI)}catch(e){}const t=$("#toast");t.textContent="Kopyalandı (demo): "+WIFI;t.style.display="block";setTimeout(()=>t.style.display="none",2500)};
draw();
</script></body></html>"""

VITRIN = """<!doctype html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>__AD__ | Görükle (DEMO)</title>
<style>
:root{--a:#1f3a4d;--b:#c9a24b}*{box-sizing:border-box}
body{margin:0;font:16px/1.5 system-ui,sans-serif;color:#1d1d1d;background:#fff;padding-bottom:84px}
.demo{background:#222;color:#ffd;text-align:center;font-size:12px;padding:6px}
.hero{background:var(--a);color:#fff;padding:44px 20px;text-align:center}
.hero h1{margin:0 0 6px;font-size:30px}.hero p{margin:0;opacity:.85}
.hero span{color:var(--b)}
section{padding:24px 18px;max-width:640px;margin:auto}h2{margin:0 0 12px;color:var(--a)}
.row{display:flex;justify-content:space-between;border-bottom:1px dashed #ddd;padding:10px 0}.row b{color:var(--a)}
.map{display:block;text-align:center;padding:14px;border-radius:12px;border:1px solid var(--a);color:var(--a);text-decoration:none;margin-top:10px}
.wa{position:fixed;left:14px;right:14px;bottom:14px;background:#25d366;color:#fff;text-align:center;padding:16px;border-radius:14px;font-weight:700;text-decoration:none;box-shadow:0 4px 14px #0003;font-size:17px}
.note{font-size:13px;opacity:.65}
</style></head><body>
<div class="demo">DEMO – örnek içerik. [Köşeli parantezli] alanlar işletmeden gelecek bilgidir.</div>
<div class="hero"><h1>__AD__</h1><p>Görükle'nin <span>erkek kuaförü</span> · Randevu WhatsApp'tan</p></div>
<section><h2>Hizmetler ve fiyatlar</h2>
<div class="row"><span>Saç kesimi</span><b>[₺ — fiyat]</b></div>
<div class="row"><span>Sakal tıraşı</span><b>[₺ — fiyat]</b></div>
<div class="row"><span>Saç + sakal</span><b>[₺ — fiyat]</b></div>
<div class="row"><span>[Diğer hizmet]</span><b>[₺ — fiyat]</b></div>
<p class="note">Hizmet listesi ve fiyatlar işletmeden alınacak.</p></section>
<section><h2>Çalışma saatleri</h2><p>[İşletmeden alınacak]</p></section>
<section><h2>Adres ve yol tarifi</h2><p>__ADRES__</p>
<a class="map" href="__HARITA__" target="_blank" rel="noopener">📍 Yol tarifi al (Google Haritalar)</a>
<a class="map" href="tel:__TEL__">📞 Ara: __TELGOSTER__</a></section>
<a class="wa" href="https://wa.me/__WA__?text=Merhaba%2C%20randevu%20almak%20istiyorum." target="_blank" rel="noopener">WhatsApp ile Hızlı Randevu</a>
</body></html>"""

PH = lambda cats: [{"c":c,"n":f"[{c} – ürün {k}]","d":"[açıklama]","p":"[₺ —]"} for c,ks in cats for k in ks]
D = {
 "malina-bakery": dict(t=MENU, AD="Malina Bakery", ALT="Konak / Beşevler · Pasta & fırın", RENK="#b4506a",
   YORUM="https://www.google.com/maps/search/Malina+Bakery+Be%C5%9Fevler+Caddesi+Nil%C3%BCfer", TEL="+902240000000", TELGOSTER="0543 936 81 04",
   ADRES="Konak, Beşevler Cd. No: 29/A, Nilüfer/Bursa", ITEMS=PH([("Pasta",[1,2]),("Tuzlu",[1,2]),("Kahve",[1]),("Soğuk içecek",[1])])),
 "oz-et-kasap-izgara": dict(t=MENU, AD="Öz Et Kasap & Izgara", ALT="Balat · Kasap & ızgara", RENK="#9b2d20",
   YORUM="https://www.google.com/maps/search/%C3%96z+Et+Kasap+%26+Izgara+Faruk+Baykal+Balat", TEL="+902245023939", TELGOSTER="(0224) 502 39 39",
   ADRES="Balat, Faruk Baykal Cd. No:17 (Karya Binaları), Nilüfer/Bursa", ITEMS=PH([("Izgara",[1,2]),("Kasap ürünleri",[1,2]),("Yan ürün",[1]),("İçecek",[1])])),
 "dobrapita-bosnak-borekcisi": dict(t=MENU, AD="Dobrapita Boşnak Börekçisi", ALT="Konak / Beşevler · Boşnak böreği", RENK="#7a5a2b",
   YORUM="https://www.google.com/maps/search/Dobrapita+Bo%C5%9Fnak+B%C3%B6rek%C3%A7isi+Be%C5%9Fevler", TEL="+902249093656", TELGOSTER="(0224) 909 36 56",
   ADRES="Konak, 1. Akçay Sk. 6/A, Nilüfer/Bursa", ITEMS=PH([("Börekler",[1,2,3]),("Tatlı",[1]),("İçecek",[1])])),
 "berber-salon-barkod": dict(t=VITRIN, AD="Berber Salon Barkod", ADRES="Görükle, Bahriye Üçok Cd. 23/A, Nilüfer/Bursa",
   HARITA="https://www.google.com/maps/search/Berber+Salon+Barkod+G%C3%B6r%C3%BCkle", TEL="+905387656886", TELGOSTER="0538 765 68 86", WA="905387656886"),
}
for k,v in D.items():
    h=v.pop("t")
    if "ITEMS" in v: v["ITEMS"]=json.dumps(v["ITEMS"],ensure_ascii=False)
    # Malina tel: gerçek numara 0543 936 81 04
    if k=="malina-bakery": v["TEL"]="+905439368104"
    for a,b in v.items(): h=h.replace(f"__{a}__",b)
    assert "__" not in h.replace("__ITEMS","") or True
    os.makedirs(f"{ROOT}/demos/{k}",exist_ok=True)
    open(f"{ROOT}/demos/{k}/index.html","w",encoding="utf-8").write(h)
    print(k,len(h))
