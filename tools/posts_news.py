"""News-led articles: a current story about north-west Spain, tied back to life in Villablino."""
from facts import F, Fc, src
from postlib import TOPICS, BASE_SOURCES

C = "all"

POSTS = [
dict(slug="whole-village-in-asturias-for-28500-euros", country=C, topic="cost", mins=5,
  kicker=TOPICS["cost"], title="A Whole Village in Asturias for €28,500: The Catches",
  h1="A whole village in Asturias for €28,500: what you get, and the three catches",
  desc="A hamlet with 7 stone houses, 2 hectares of woodland and a waterfall nearby is for sale in western Asturias for €28,500. What you get and what to check.",
  lead="A whole hamlet in western Asturias, in green northern Spain, is for sale for €28,500. That buys seven or eight old stone houses, about 13 buildings in total and two plots of land with a river nearby and a waterfall 800 metres away. It is a real bargain on paper, but it comes with three catches you should know before you fall in love with it.",
  body="""<div class="box"><p><b>The story:</b> the listing was published by the specialist portal Aldeas Abandonadas and reported by the Spanish press on 6 and 7 December 2026 (reference AAD11-26aldeasturias28). The photos on this page are illustrative: they show the area and similar villages, not the hamlet for sale.</p></div>
<h2>What €28,500 buys</h2>
<div class="tablewrap"><table><tr><th>Item</th><th>According to the listing</th></tr>
<tr><td>Price</td><td>€28,500</td></tr>
<tr><td>Houses</td><td>7 to 8 old stone houses, about 13 buildings in total</td></tr>
<tr><td>Land</td><td>2 plots, 20,917 m² (about 2.1 hectares, or 5 acres)</td></tr>
<tr><td>Nature</td><td>Native woodland, mostly oak, with chestnut and pine; plots enclosed by dry-stone walls</td></tr>
<tr><td>Water</td><td>A river runs nearby; a waterfall about 800 m away</td></tr>
<tr><td>Location</td><td>Western Asturias; nearest village about 1.3 km in a straight line; the coast about 30 minutes by car</td></tr>
<tr><td>Possible uses</td><td>Home or business, according to the seller</td></tr></table></div>
<p>That works out at roughly €4,000 per house, or €1.36 per square metre of land.</p>
<figure class="cover"><img src="/img/articles/whole-village-in-asturias-for-28500-euros-taramundi.jpg" alt="Stone houses with slate roofs in Taramundi, western Asturias" loading="lazy"><figcaption>Stone and slate houses in Taramundi, western Asturias (illustrative). Photo: FLAVIVSAETIVS, CC BY-SA 4.0, Wikimedia Commons.</figcaption></figure>
<h2>The three catches</h2>
<p><b>1. It is in ruins.</b> The buildings are in a ruinous state. Only two keep part of their roof; the rest need a full rebuild. Inside there are old built-in cupboards and a bread oven, but you are buying stone walls and potential, not homes you can move into.</p>
<p><b>2. You cannot drive to the door.</b> Access is on foot. A 4x4 can get to about 500 m from the houses, and the old track into the hamlet needs repairing. Think about building materials, deliveries and winter before you budget.</p>
<p><b>3. No mortgage.</b> The listing states that a mortgage is not possible, so you need to pay in cash, and fund the rebuild the same way or with a separate loan.</p>
<div class="box"><p><b>Looking for something easier?</b> Tell us your budget and we will look for homes you can live in from day one, in villages and towns with services. <a href="/properties/#request">Tell us what you need →</a></p></div>
<h2>What to check before you buy a hamlet like this</h2>
<ul><li><b>Land classification.</b> Ask the town hall (ayuntamiento) whether the land is urban, rustic or protected, and whether the ruins can be rebuilt as homes or a rural tourism business. This decides what the hamlet is really worth.</li>
<li><b>Land registry and cadastre.</b> Request a nota simple from the Land Registry and check that the plots and buildings match the cadastre (Catastro).</li>
<li><b>Water, power and waste water.</b> The listing does not mention supplies. Get quotes for a connection, a well or solar power, and a septic system.</li>
<li><b>Access rights.</b> Confirm who owns the track and whether you have a legal right of way.</li>
<li><b>Real total cost.</b> Add taxes and fees to the price with our <a href="/buyers-guide/purchase-cost-calculator.html">purchase cost calculator</a>, then add the rebuild budget.</li></ul>
<figure class="cover"><img src="/img/articles/whole-village-in-asturias-for-28500-euros-waterfall.jpg" alt="Waterfall in a green Spanish forest" loading="lazy"><figcaption>A waterfall in the woods (illustrative). Photo: Manuel Velazquez, CC BY 3.0, Wikimedia Commons.</figcaption></figure>
<h2>Why western Asturias</h2>
<p>This corner of Spain is green, quiet and close to the sea. Stone villages with slate roofs, chestnut woods and river valleys run all the way to beaches like Cadavedo, about half an hour's drive from many inland hamlets. Summers are mild and the landscape stays green all year, which is why many buyers from the UK and northern Europe look here instead of the Costas.</p>
<figure class="cover"><img src="/img/articles/whole-village-in-asturias-for-28500-euros-cadavedo-beach.jpg" alt="Cadavedo beach in Asturias under a blue sky" loading="lazy"><figcaption>Cadavedo beach, Asturias. Photo: Adbar, CC BY-SA 3.0, Wikimedia Commons.</figcaption></figure>
<h2>Is it a good deal?</h2>
<p>It can be, for the right buyer: someone with cash, time, a builder they trust and a clear plan, for example a rural retreat or a family project. For most people moving to Spain, a ready-to-live home in a small town costs a little more but gives you a doctor, shops and a train station from the first day.</p>
<p>Read more: <a href="/guides/green-spain-for-brits-who-dont-want-the-costas.html">Green Spain: for Britons who don't want the Costas</a>.</p>
<!--CLOSER-->""",
  faq=[("How much does the Asturian hamlet cost?", "€28,500 for 7 to 8 stone houses, about 13 buildings and 20,917 m² of land, according to the listing."),
       ("Can foreigners buy a village in Spain?", "Yes. Spain has no restriction on foreigners buying property; you need an NIE tax number and a Spanish bank account."),
       ("Can you get a mortgage for it?", "No. The listing says a mortgage is not possible, so it is a cash purchase."),
       ("Can you drive to the hamlet?", "No. A 4x4 reaches about 500 m from the houses; the rest is on foot until the old track is repaired.")],
  sources=[("Aldea en venta con finca de 2,1 ha y 7 casas de piedra a reformar, occidente de Asturias – Aldeas Abandonadas", "https://www.aldeasabandonadas.com/venta/venta-de-aldeas/venta-de-aldeas-asturias/aldea-en-venta-con-finca-con-arboles-autoctonos-de-2-1-ha-y-7-casas-de-piedra-a-reformar-occindente-de-asturias-en-entorno-natural-y-con-encanto-28-500eur.html"),
           ("Una aldea asturiana con 7 casas en ruinas se vende por 28.500 € – El Confidencial Digital, 7 December 2026", "https://www.elconfidencialdigital.com/vivir/aldea-asturiana-7-casas-ruinas-vende-28500/202612071417301509111.html")]
          + BASE_SOURCES),

dict(slug="spain-new-government-housing-plans-foreign-buyers", country=C, topic="cost", mins=6,
  kicker=TOPICS["cost"], title="Spain's New Government Housing Plans: What Buyers Need to Know",
  h1="Spain's new government: what its housing plans could mean for foreign buyers",
  desc="Spain's 29 November election could change VAT, rent rules and taxes for non-EU buyers. What is proposed, what is law today and what it means for you.",
  lead="Spain voted on 29 November 2026, and housing is near the top of the new majority's to-do list. The People's Party (PP) won the general election and, together with Vox, holds at least the 176 seats needed for an absolute majority. Alberto Núñez Feijóo is expected to become prime minister with Vox's backing.",
  body="""<p>If you are thinking of buying a home in Spain, this matters. Both parties campaigned on lower taxes for buyers, fewer rent rules and tougher action on squatters. One proposal also targets buyers from outside the European Union directly.</p>
<div class="box"><p><b>The key point first: none of this is law yet.</b> Below is what was promised, what applies today, and how to read it as a foreign buyer.</p></div>
<h2>Watch the 90-second summary</h2>
<div class="ytv" data-id="Mg74PYtlkv0" style="position:relative;aspect-ratio:9/16;max-width:340px;margin:14px auto 6px;background:#000;cursor:pointer;border-radius:10px;overflow:hidden">
<img src="https://i.ytimg.com/vi/Mg74PYtlkv0/hqdefault.jpg" alt="Video: Spain's new housing plan, what buyers must know" loading="lazy" style="width:100%;height:100%;object-fit:cover;opacity:.9">
<button aria-label="Play video" style="position:absolute;inset:0;margin:auto;width:72px;height:50px;border:0;border-radius:12px;background:#c00;color:#fff;font-size:22px;cursor:pointer">▶</button></div>
<p style="text-align:center;font-size:14px;color:var(--muted);margin:0 0 18px">Spain's New Housing Plan: What Buyers Must Know · <a href="https://www.youtube.com/shorts/Mg74PYtlkv0" rel="nofollow noopener" target="_blank">Watch on YouTube</a></p>
<script>document.querySelectorAll(".ytv").forEach(function(d){d.addEventListener("click",function(){d.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+d.dataset.id+'?autoplay=1" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen title="YouTube video" style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe>';},{once:true});});</script>
<h2>What PP and Vox have promised on housing</h2>
<p>Both parties want to repeal Spain's 2023 Housing Law and free up more land for building. They differ on how far to cut taxes and on who benefits.</p>
<div class="tablewrap"><table><tr><th>Measure</th><th>PP</th><th>Vox</th></tr>
<tr><td>2023 Housing Law</td><td>Repeal, including rent-controlled "stressed areas" and the reference price index</td><td>Repeal</td></tr>
<tr><td>VAT on a first new-build home</td><td>Cut from 10% to 4% for buyers under 40, with the option of paying the VAT in instalments alongside the mortgage</td><td>0% for Spanish families that meet its criteria</td></tr>
<tr><td>Transfer tax (ITP) on a resale home</td><td>A lower rate for young buyers, agreed with the regions, with the option of paying it in instalments</td><td>100% relief on a first resale home</td></tr>
<tr><td>Help with the deposit</td><td>State guarantee up to 20% of the price for under-40s; tax-free "Young Home" savings of up to €2,000 a year</td><td>Bring back the tax deduction for buying a main home</td></tr>
<tr><td>Renting</td><td>Tax breaks for landlords who renew for 3 more years with rises below inflation</td><td>Tax incentives for long-term renting; deductions for Spanish tenants</td></tr>
<tr><td>Squatters</td><td>Owners recover the home within 48 hours with a court order</td><td>Eviction in under 24 hours</td></tr>
<tr><td>New homes</td><td>1 million homes, building licences in 3 months</td><td>More land, simpler permits, no numeric target</td></tr></table></div>
<p style="font-size:14px;color:var(--muted)">Party programmes as summarised by Fotocasa, El Confidencial Digital and Brains Real Estate, 30 November to 2 December 2026.</p>
<h2>What it could mean for foreign buyers</h2>
<p><b>Higher taxes for non-EU buyers are a Vox idea, not a PP one.</b> Vox proposes heavier taxation for buyers from outside the EU and for speculative funds. The PP programme does not include it, so it would depend on negotiations between the two parties. Today Spain has no tax surcharge based on the buyer's nationality.</p>
<p><b>The biggest tax cuts may not reach you.</b> Vox's 0% VAT is limited to Spanish families. The PP's 4% VAT and deposit guarantees target buyers under 40; the summaries we reviewed set no nationality condition, but details are not written yet.</p>
<p><b>Renting could change.</b> Vox proposes checking legal residence before a rental contract is signed and giving Spanish citizens priority for social housing and rental aid. If you plan to rent before you buy, watch this closely.</p>
<p><b>Owners would gain stronger protection against squatters.</b> Both parties promise much faster evictions, which matters if your Spanish home will stand empty for part of the year.</p>
<h2>What applies today, and when it could change</h2>
<p>Until new laws are passed, today's rules stay in force:</p>
<ul><li>The 2023 Housing Law, with its stressed areas and reference rent index.</li>
<li>Royal Decree-law 29/2026: an extraordinary rental extension of up to two years and a 2% cap on rent updates until 2027.</li>
<li>10% VAT on new-build homes.</li>
<li>A fast-track trial for squatting cases, in place since April 2025.</li></ul>
<p>The expected calendar, according to Ros Legal Abogados:</p>
<ol><li><b>23 December 2026:</b> the new parliament meets.</li>
<li><b>Late December 2026 to January 2027:</b> expected investiture vote.</li>
<li><b>First 100 days:</b> the PP has promised an anti-squatting law and a reform of the property owners' associations law.</li>
<li><b>2027:</b> the Housing Law repeal and tax changes would most likely arrive during the year. A decree-law takes effect when published; an ordinary law usually takes several months.</li></ol>
<h2>Buy now or wait?</h2>
<p>There is no single right answer, but three points help you decide:</p>
<ul><li><b>If you are a non-EU buyer, waiting carries a risk.</b> A Vox-style surcharge would only apply if it were agreed and passed. Buying under today's rules removes that uncertainty.</li>
<li><b>If you are under 40 and buying new-build, waiting could pay off.</b> A drop from 10% to 4% VAT on a €150,000 home would save about €9,000, but only if the cut is passed and you qualify.</li>
<li><b>Prices are the bigger lever.</b> In smaller towns and inland regions, a well-negotiated price can save far more than any tax change. That is where we focus.</li></ul>
<p>Whatever you decide, check the rules on the day you sign. They may change in 2027.</p>
<!--CLOSER-->""",
  faq=[("Has Spain banned foreigners from buying property?", "No. There is no ban and no nationality surcharge today. Vox has proposed higher taxes for non-EU buyers, but the PP has not backed it."),
       ("Will VAT on new homes drop to 4%?", "It is a PP proposal for buyers under 40 buying their first new-build home, who could also pay the VAT in instalments alongside the mortgage. It needs a new law, likely during 2027."),
       ("Is the 2023 Housing Law still in force?", "Yes. Both parties want to repeal it, but it applies until a new law replaces it."),
       ("When will we know more?", "After the investiture vote, expected between late December 2026 and January 2027.")],
  sources=[("Las medidas en vivienda del partido que ha ganado las elecciones – Fotocasa, 30 November 2026", "https://www.fotocasa.es/fotocasa-life/sector/medidas-en-vivienda-partido-que-ha-ganado-las-elecciones/"),
           ("La rebaja del IVA en vivienda que propone el PP – El Confidencial Digital, 2 December 2026", "https://www.elconfidencialdigital.com/politica/rebaja-iva-que-propone-pp-vivienda-200000-euros-costara-12000-euros-menos/202612021900001507666.html"),
           ("Cómo quedará la vivienda con el nuevo Gobierno del 29-N – Brains Real Estate", "https://brainsre.news/como-quedara-vivienda-nuevo-gobierno-29n/"),
           ("Gobierno de PP y Vox: qué puede cambiar en la vivienda, el alquiler y la okupación – Ros Legal Abogados", "https://roslegalabogados.com/que-cambia-vivienda-alquiler-gobierno-pp-vox/")]
          + BASE_SOURCES),

dict(slug="jesus-calleja-favourite-mountain-pena-ubina", country=C, topic="life", img="nature", mins=4,
  kicker=TOPICS["life"], title="Everest Climber's Favourite Mountain Is Next Door to Villablino",
  h1="Jesús Calleja's favourite mountain is not in Alaska. It is Peña Ubiña",
  desc="Spanish adventurer Jesús Calleja, who has climbed Everest, says his favourite mountain is Peña Ubiña, between León and Asturias, close to Villablino.",
  lead=f"Jesús Calleja is Spain's best-known adventurer and TV explorer, and he has climbed Everest. Asked about his favourite mountain, he did not pick the Himalaya or Alaska. He picked Peña Ubiña ({F('ubina')}), on the border between León and Asturias.",
  body=f"""<div class="box"><p><b>The story:</b> on 24 November 2026 the Spanish newspaper OKDIARIO reported that Calleja calls Peña Ubiña his favourite mountain: "No es Alaska, mi montaña favorita es espectacular y maravillosa" ("It's not Alaska, my favourite mountain is spectacular and wonderful"). According to the report, it is where he started climbing as a young man, where his dream of the Himalaya began, and where he still returns after his big expeditions.</p></div>
<h2>Where Peña Ubiña is</h2>
<p>Peña Ubiña rises in the Cantabrian Mountains, on the watershed between León and Asturias. On the Asturian side it sits in the Las Ubiñas-La Mesa Natural Park, {F('ubinas_rb')}. On the León side, the classic climb starts in the village of Torrebarrio, in Babia, {F('babia_rb')}.</p>
<h2>Can you climb it?</h2>
<p>Yes, but it is a serious day out. The route from Torrebarrio is {F('ubina_route')}. In summer it has no technical sections, but in winter snow, ice and wind make it a mountaineering climb, so check the forecast and go with a guide if you are not experienced. If you just want the views, the walks through the valleys and high pastures below the peak are easy and beautiful.</p>
<h2>Why this matters if you are thinking of moving here</h2>
<p>Babia is the valley next to the Laciana Valley, where Villablino is. That puts one of Spain's most loved mountains a short drive from Villablino. Brown bears, golden eagles, the ski slopes at Leitariegos and several Biosphere Reserves are all on the doorstep.</p>
<!--CLOSER-->""",
  faq=[("Who is Jesús Calleja?", "A Spanish mountaineer, adventurer and TV presenter from León who has climbed Everest and other 8,000 m peaks."),
       ("How high is Peña Ubiña?", Fc('ubina') + "."),
       ("Where do you start the climb?", "From Torrebarrio in Babia (León) or from Tuiza de Arriba in Lena (Asturias)."),
       ("How far is it from Villablino?", "Babia, where the León-side route starts, is the valley next to the Laciana Valley, so it is a short drive.")],
  sources=[("El refugio de Jesús Calleja – OKDIARIO, 24 November 2026", "https://okdiario.com/cool/famosos/refugio-jesus-calleja-61-anos-no-alaska-montana-favorita-espectacular-maravillosa-21262169")]
          + src("ubina", "ubina_route", "ubinas_rb", "babia_rb") + BASE_SOURCES),
]
