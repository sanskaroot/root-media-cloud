(function () {
  "use strict";

  var xhr = new XMLHttpRequest();
  xhr.open("GET", "reel_data.json", false);
  xhr.send(null);
  var DATA = JSON.parse(xhr.responseText);

  var TOTAL = DATA.total_duration;
  var SEGMENTS = DATA.segments;
  var WORDS = DATA.words;

  var plateBg = document.getElementById("plate-bg");
  var canvas = document.getElementById("fx-canvas");
  var ctx = canvas.getContext("2d");
  var progressFill = document.getElementById("progress-fill");
  var themePill = document.getElementById("theme-pill");
  var sceneRoot = document.getElementById("scene-root");
  var captionZone = document.getElementById("caption-zone");

  var motes = [];
  for (var i = 0; i < 36; i++) {
    var s = (i * 9301 + 49297) % 233280;
    motes.push({
      x: 40 + (s / 233280) * 1000,
      y: 80 + (((s * 7 + 13) % 233280) / 233280) * 1760,
      r: 3 + (i % 4) * 2.5,
      vy: 45 + (i % 5) * 18,
      ph: i * 0.6,
    });
  }

  function drawThemeFX(t, theme) {
    ctx.clearRect(0, 0, 1080, 1920);
    var color =
      theme === "tech" ? "96, 165, 250" :
      theme === "nature" ? "52, 211, 153" :
      theme === "physics" ? "56, 189, 248" :
      "251, 191, 36";

    // Moving diagonal aura sweep
    var sweepY = ((t * 175) % 2400) - 300;
    var sw = ctx.createLinearGradient(0, sweepY - 220, 1080, sweepY + 220);
    sw.addColorStop(0, "rgba(" + color + ", 0)");
    sw.addColorStop(0.5, "rgba(" + color + ", 0.14)");
    sw.addColorStop(1, "rgba(" + color + ", 0)");
    ctx.fillStyle = sw;
    ctx.fillRect(0, 0, 1080, 1920);

    for (var j = 0; j < motes.length; j++) {
      var m = motes[j];
      var y = (m.y - t * m.vy) % 2000;
      if (y < -40) y += 2000;
      var x = m.x + Math.sin(t * 1.2 + m.ph) * 35;
      ctx.fillStyle = "rgba(" + color + ", 0.65)";
      ctx.beginPath();
      ctx.arc(x, y, m.r, 0, Math.PI * 2);
      ctx.fill();
    }
  }

  function renderSceneHTML(seg, p) {
    var s = seg.scene;

    if (s === "ai_prompt_library") {
      var books = Math.min(100, Math.round(p * 120));
      return (
        '<div style="width:880px;background:rgba(15,23,42,0.82);border:2px solid #3B82F6;border-radius:36px;padding:42px;color:#fff;box-shadow:0 24px 64px rgba(0,0,0,0.55);">' +
        '<div style="font-size:24px;font-weight:800;color:#60A5FA;letter-spacing:.08em;">🤖 AI KNOWLEDGE ENGINE</div>' +
        '<div style="font-size:48px;font-weight:800;margin-top:14px;">दुनिया की हर किताब</div>' +
        '<div style="margin-top:26px;background:#020617;border-radius:22px;padding:24px;font-family:monospace;font-size:24px;color:#93C5FD;">' +
        '<div>&gt; Training Corpus: <span style="color:#34D399;">Science + Philosophy + History</span></div>' +
        '<div style="margin-top:10px;">&gt; Indexed: <span style="color:#FBBF24;">' + books + '% COMPLETE</span></div></div></div>'
      );
    }

    if (s === "filter_beliefs") {
      var w = Math.round(Math.min(1, p * 2.1) * 300);
      return (
        '<div style="width:860px;text-align:center;">' +
        '<div style="background:rgba(15,23,42,0.84);border:2px solid #EF4444;border-radius:34px;padding:44px;color:#fff;">' +
        '<div style="font-size:26px;font-weight:800;color:#FCA5A5;">PROMPT CONSTRAINT</div>' +
        '<div style="position:relative;display:inline-block;font-size:58px;font-weight:800;color:#94A3B8;margin-top:20px;">धर्म और शास्त्र अलग' +
        '<svg style="position:absolute;left:-8px;top:54%;width:calc(100% + 16px);height:18px;" viewBox="0 0 300 18">' +
        '<line x1="0" y1="9" x2="' + w + '" y2="9" stroke="#EF4444" stroke-width="10" stroke-linecap="round"/></svg></div>' +
        '<div style="margin-top:28px;font-size:32px;font-weight:700;color:#60A5FA;">⚡ ONLY PURE REASONING</div></div></div>'
      );
    }

    if (s === "logic_query_terminal") {
      var txt = "क्या ईश्वर का कोई तार्किक आधार है?";
      var n = Math.max(1, Math.round(Math.min(1, p * 1.6) * txt.length));
      return (
        '<div style="width:880px;background:#0F172A;border:3px solid #38BDF8;border-radius:34px;padding:42px;color:#fff;">' +
        '<div style="font-size:22px;color:#38BDF8;font-family:monospace;">CHATGPT • PURE LOGIC MODE</div>' +
        '<div style="margin-top:24px;font-size:44px;font-weight:800;line-height:1.35;color:#F8FAFC;">' + txt.slice(0, n) + '|</div></div>'
      );
    }

    if (s === "chatgpt_reply_card") {
      return (
        '<div style="width:880px;background:rgba(15,23,42,0.88);border:2px solid #60A5FA;border-radius:34px;padding:42px;color:#fff;">' +
        '<div style="font-size:24px;font-weight:800;color:#60A5FA;">💬 CHATGPT RESPONSE</div>' +
        '<div style="font-size:44px;font-weight:800;margin-top:16px;color:#F8FAFC;">“यह सवाल बहुत गहरा है...”</div>' +
        '<div style="margin-top:22px;display:flex;gap:14px;">' +
        '<span style="background:#1E293B;padding:12px 22px;border-radius:999px;font-size:22px;color:#93C5FD;">न कोई शास्त्र</span>' +
        '<span style="background:#2563EB;padding:12px 22px;border-radius:999px;font-size:22px;font-weight:800;color:#fff;">सिर्फ़ शुद्ध लॉजिक ✔</span></div></div>'
      );
    }

    if (s === "kitchen_analogy") {
      return (
        '<div style="width:880px;text-align:center;color:#fff;">' +
        '<div style="background:rgba(15,23,42,0.82);border:2px solid #FBBF24;border-radius:34px;padding:40px;">' +
        '<div style="font-size:24px;font-weight:800;color:#FDE047;">🍲 ANALOGY • रसोई का उदाहरण</div>' +
        '<div style="display:flex;justify-content:center;align-items:center;gap:20px;margin-top:24px;font-size:34px;font-weight:800;">' +
        '<div style="background:#1E293B;padding:22px 30px;border-radius:22px;">खाना</div><span>←</span>' +
        '<div style="background:#1E293B;padding:22px 30px;border-radius:22px;">रसोई</div><span>←</span>' +
        '<div style="background:#F59E0B;color:#0F172A;padding:22px 30px;border-radius:22px;">मूल स्रोत?</div></div></div></div>'
      );
    }

    if (s === "forest_watch_find") {
      return (
        '<div style="width:860px;text-align:center;color:#fff;">' +
        '<div style="background:rgba(15,23,42,0.72);border:2px solid #34D399;border-radius:34px;padding:40px;">' +
        '<div style="font-size:24px;font-weight:800;color:#6EE7B7;">🌲 जंगल में मिली घड़ी</div>' +
        '<div style="font-size:56px;font-weight:800;color:#FDE047;margin-top:14px;">⌚ बिल्कुल सटीक समय!</div>' +
        '<div style="font-size:28px;color:#E2E8F0;margin-top:14px;">Precision Gears • Exact Timing</div></div></div>'
      );
    }

    if (s === "watchmaker_question") {
      return (
        '<div style="width:860px;text-align:center;color:#fff;">' +
        '<div style="background:rgba(15,23,42,0.82);border:2px solid #FBBF24;border-radius:34px;padding:42px;">' +
        '<div style="font-size:54px;font-weight:800;color:#FDE047;">इसे बनाया किसने?</div>' +
        '<div style="font-size:30px;color:#CBD5E1;margin-top:16px;">जब एक घड़ी अपने आप नहीं बनती — तो यह विशाल ब्रह्मांड?</div></div></div>'
      );
    }

    if (s === "small_understanding") {
      return (
        '<div style="width:860px;text-align:center;color:#fff;">' +
        '<div style="background:rgba(15,23,42,0.82);border:2px solid #38BDF8;border-radius:34px;padding:42px;">' +
        '<div style="font-size:48px;font-weight:800;color:#38BDF8;">विशाल ब्रह्मांड</div>' +
        '<div style="font-size:28px;color:#94A3B8;margin:14px 0;">बनाम</div>' +
        '<div style="font-size:42px;font-weight:800;color:#FDE047;">हमारी छोटी समझ ✨</div></div></div>'
      );
    }

    if (s === "divine_mandala_question") {
      var rot = (p * 90).toFixed(1);
      return (
        '<div style="text-align:center;color:#fff;">' +
        '<svg width="420" height="420" viewBox="0 0 420 420">' +
        '<g transform="rotate(' + rot + ' 210 210)">' +
        '<circle cx="210" cy="210" r="165" fill="none" stroke="#FBBF24" stroke-width="4" stroke-dasharray="14 10"/>' +
        '<polygon points="210,35 360,295 60,295" fill="none" stroke="#FDE047" stroke-width="4"/>' +
        '<polygon points="210,385 360,125 60,125" fill="none" stroke="#FDE047" stroke-width="4"/></g>' +
        '<circle cx="210" cy="210" r="54" fill="rgba(251,191,36,0.28)" stroke="#FDE047" stroke-width="3"/>' +
        '<text x="210" y="226" text-anchor="middle" fill="#FDE047" font-size="44" font-weight="800">ॐ</text></svg>' +
        '<div style="font-size:56px;font-weight:800;color:#FDE047;text-shadow:0 4px 24px rgba(0,0,0,0.8);">क्या कोई परम शक्ति है?</div></div>'
      );
    }

    if (s === "pillar1_existence") {
      return (
        '<div style="width:860px;text-align:center;background:rgba(15,23,42,0.78);border:2px solid #FBBF24;border-radius:36px;padding:44px;color:#fff;">' +
        '<div style="font-size:26px;font-weight:800;color:#FBBF24;">PILLAR 01 / 04</div>' +
        '<div style="font-size:60px;font-weight:800;margin-top:14px;">यह ब्रह्मांड है ही क्यों?</div>' +
        '<div style="font-size:30px;color:#CBD5E1;margin-top:16px;">Why is there Something instead of Nothing?</div></div>'
      );
    }

    if (s === "physics_vs_why") {
      return (
        '<div style="display:flex;gap:22px;width:900px;">' +
        '<div style="flex:1;background:rgba(15,23,42,0.85);border:2px solid #3B82F6;border-radius:30px;padding:34px;color:#fff;text-align:center;">' +
        '<div style="font-size:48px;">🔭</div><div style="font-size:34px;font-weight:800;color:#60A5FA;margin-top:10px;">Physics: HOW</div>' +
        '<div style="font-size:24px;color:#CBD5E1;margin-top:12px;">ब्रह्मांड कैसे चलता है</div></div>' +
        '<div style="flex:1;background:rgba(15,23,42,0.85);border:2px solid #FBBF24;border-radius:30px;padding:34px;color:#fff;text-align:center;">' +
        '<div style="font-size:48px;">✨</div><div style="font-size:34px;font-weight:800;color:#FBBF24;margin-top:10px;">Mystery: WHY</div>' +
        '<div style="font-size:24px;color:#FDE68A;margin-top:12px;">अस्तित्व में कैसे आया?</div></div></div>'
      );
    }

    if (s === "big_bang_origin") {
      var rad = Math.round(30 + p * 140);
      return (
        '<div style="text-align:center;color:#fff;">' +
        '<svg width="380" height="380" viewBox="0 0 380 380">' +
        '<circle cx="190" cy="190" r="' + rad + '" fill="rgba(251,191,36,0.22)" stroke="#FBBF24" stroke-width="5"/>' +
        '<circle cx="190" cy="190" r="' + Math.round(rad * 0.55) + '" fill="rgba(253,224,71,0.45)"/>' +
        '<circle cx="190" cy="190" r="18" fill="#fff"/></svg>' +
        '<div style="font-size:48px;font-weight:800;color:#FDE047;">BIG BANG के नियमों का आधार?</div></div>'
      );
    }

    if (s === "atom_gravity_laws") {
      var ang = (p * 360).toFixed(1);
      return (
        '<div style="text-align:center;color:#fff;width:860px;">' +
        '<div style="font-size:26px;font-weight:800;color:#38BDF8;margin-bottom:16px;">PILLAR 02 / 04 • COSMIC ORDER</div>' +
        '<svg width="360" height="360" viewBox="0 0 360 360">' +
        '<ellipse cx="180" cy="180" rx="140" ry="52" fill="none" stroke="#38BDF8" stroke-width="4" transform="rotate(' + ang + ' 180 180)"/>' +
        '<ellipse cx="180" cy="180" rx="140" ry="52" fill="none" stroke="#60A5FA" stroke-width="4" transform="rotate(' + (parseFloat(ang) + 60) + ' 180 180)"/>' +
        '<ellipse cx="180" cy="180" rx="140" ry="52" fill="none" stroke="#FBBF24" stroke-width="4" transform="rotate(' + (parseFloat(ang) + 120) + ' 180 180)"/>' +
        '<circle cx="180" cy="180" r="24" fill="#FBBF24"/></svg>' +
        '<div style="font-size:44px;font-weight:800;">गुरुत्वाकर्षण • प्रकाश • परमाणु</div></div>'
      );
    }

    if (s === "fine_tuning_dials") {
      return (
        '<div style="width:860px;background:rgba(15,23,42,0.82);border:2px solid #38BDF8;border-radius:34px;padding:40px;color:#fff;">' +
        '<div style="font-size:26px;font-weight:800;color:#38BDF8;margin-bottom:22px;">⚙️ FINE-TUNED CONSTANTS</div>' +
        '<div style="margin-bottom:16px;"><div style="font-size:26px;">Gravity Constant</div><div style="height:16px;background:#1E293B;border-radius:999px;margin-top:8px;"><div style="height:100%;width:72%;background:#38BDF8;border-radius:999px;"></div></div></div>' +
        '<div style="margin-bottom:16px;"><div style="font-size:26px;">Speed of Light</div><div style="height:16px;background:#1E293B;border-radius:999px;margin-top:8px;"><div style="height:100%;width:86%;background:#FBBF24;border-radius:999px;"></div></div></div>' +
        '<div style="font-size:30px;font-weight:800;color:#FDE047;margin-top:20px;">ज़रा भी बदलाव = जीवन असंभव!</div></div>'
      );
    }

    if (s === "consciousness_spark") {
      return (
        '<div style="text-align:center;color:#fff;width:860px;">' +
        '<div style="display:inline-block;padding:12px 28px;border-radius:999px;background:rgba(251,191,36,0.2);border:2px solid #FBBF24;font-size:24px;font-weight:800;color:#FDE047;">PILLAR 03 / 04 • THE GREATEST MYSTERY</div>' +
        '<div style="font-size:64px;font-weight:800;margin-top:24px;text-shadow:0 4px 20px rgba(0,0,0,0.85);">चेतना आई कहाँ से?</div>' +
        '<div style="font-size:32px;color:#FDE68A;margin-top:14px;">Where does Awareness come from?</div></div>'
      );
    }

    if (s === "atoms_love_dreams") {
      return (
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;width:840px;">' +
        '<div style="background:rgba(15,23,42,0.82);border:2px solid #FBBF24;border-radius:28px;padding:34px;text-align:center;color:#fff;"><div style="font-size:52px;">⚛️</div><div style="font-size:30px;font-weight:800;margin-top:10px;">Atoms</div></div>' +
        '<div style="background:rgba(15,23,42,0.82);border:2px solid #F43F5E;border-radius:28px;padding:34px;text-align:center;color:#fff;"><div style="font-size:52px;">❤️</div><div style="font-size:30px;font-weight:800;margin-top:10px;">प्यार और दुख</div></div>' +
        '<div style="background:rgba(15,23,42,0.82);border:2px solid #38BDF8;border-radius:28px;padding:34px;text-align:center;color:#fff;grid-column:span 2;"><div style="font-size:52px;">🌙</div><div style="font-size:32px;font-weight:800;margin-top:8px;">सपने और अनुभूति</div></div></div>'
      );
    }

    if (s === "who_am_i_mirror") {
      return (
        '<div style="text-align:center;background:rgba(15,23,42,0.80);border:2px solid #FDE047;border-radius:40px;padding:52px;width:820px;color:#fff;">' +
        '<div style="font-size:82px;font-weight:800;color:#FDE047;">मैं कौन हूँ?</div>' +
        '<div style="font-size:30px;color:#CBD5E1;margin-top:18px;">Science is still searching the answer...</div></div>'
      );
    }

    if (s === "dna_information_code") {
      return (
        '<div style="width:860px;background:rgba(6,78,59,0.78);border:2px solid #34D399;border-radius:36px;padding:42px;color:#fff;">' +
        '<div style="font-size:24px;font-weight:800;color:#34D399;">PILLAR 04 / 04 • BIOLOGICAL CODE</div>' +
        '<div style="font-size:52px;font-weight:800;margin-top:12px;">DNA = जीवन का कोड</div>' +
        '<div style="margin-top:22px;background:rgba(2,6,23,0.75);padding:22px;border-radius:20px;font-family:monospace;font-size:28px;color:#6EE7B7;letter-spacing:0.14em;">' +
        'ATCG • GCTA • TAGC • CGAT</div></div>'
      );
    }

    if (s === "honeycomb_sacred_grid") {
      return (
        '<div style="text-align:center;background:rgba(15,23,42,0.78);border:2px solid #FBBF24;border-radius:36px;padding:44px;width:840px;color:#fff;">' +
        '<div style="font-size:66px;">🐝 ⬡ ⬡ ⬡</div>' +
        '<div style="font-size:48px;font-weight:800;color:#FDE047;margin-top:16px;">प्रकृति के सटीक पैटर्न</div>' +
        '<div style="font-size:28px;color:#E2E8F0;margin-top:12px;">क्या इनके पीछे कोई मूल सिद्धांत है?</div></div>'
      );
    }

    if (s === "four_pillars_synthesis") {
      var list = ["1. ब्रह्मांड का अस्तित्व", "2. प्रकृति के नियम", "3. चेतना का रहस्य", "4. जीवन की जटिलता"];
      var active = Math.min(4, 1 + Math.floor(p * 4));
      var out = '<div style="width:840px;display:flex;flex-direction:column;gap:16px;">';
      for (var k = 0; k < 4; k++) {
        var on = k < active;
        out += '<div style="padding:26px 34px;border-radius:24px;background:' + (on ? "rgba(251,191,36,0.92)" : "rgba(15,23,42,0.78)") + ';color:' + (on ? "#0F172A" : "#94A3B8") + ';font-size:34px;font-weight:800;">' + list[k] + '</div>';
      }
      return out + '</div>';
    }

    if (s === "supreme_intelligence_halo") {
      return (
        '<div style="text-align:center;color:#fff;width:880px;">' +
        '<div style="font-size:90px;">✨</div>' +
        '<div style="font-size:58px;font-weight:800;color:#FDE047;text-shadow:0 4px 24px rgba(0,0,0,0.9);">कोई परम बुद्धि या मूल वास्तविकता?</div></div>'
      );
    }

    if (s === "science_vs_belief_scale") {
      return (
        '<div style="width:880px;background:rgba(15,23,42,0.88);border:2px solid #F59E0B;border-radius:34px;padding:42px;color:#fff;text-align:center;">' +
        '<div style="font-size:30px;font-weight:800;color:#FBBF24;">⚖️ HONEST DISTINCTION</div>' +
        '<div style="font-size:44px;font-weight:800;margin-top:18px;">वैज्ञानिक रूप से साबित नहीं</div>' +
        '<div style="font-size:28px;color:#CBD5E1;margin-top:14px;">AI की अपनी कोई धार्मिक आस्था नहीं होती — यह केवल दार्शनिक तर्क है।</div></div>'
      );
    }

    if (s === "philosophy_science_bridge") {
      return (
        '<div style="display:flex;align-items:center;justify-content:center;gap:24px;width:880px;color:#fff;">' +
        '<div style="background:rgba(37,99,235,0.85);padding:34px;border-radius:28px;font-size:34px;font-weight:800;">🔬 विज्ञान</div>' +
        '<div style="font-size:40px;color:#FBBF24;">⟷</div>' +
        '<div style="background:rgba(217,119,6,0.85);padding:34px;border-radius:28px;font-size:34px;font-weight:800;">🕉️ दर्शन</div></div>'
      );
    }

    if (s === "cosmic_eye_question") {
      return (
        '<div style="text-align:center;color:#fff;width:880px;">' +
        '<div style="font-size:58px;font-weight:800;color:#F8FAFC;line-height:1.3;text-shadow:0 4px 24px rgba(0,0,0,0.9);">' +
        'क्या हम इस ब्रह्मांड को वास्तव में समझ भी पाए हैं?</div></div>'
      );
    }

    return (
      '<div style="text-align:center;color:#fff;width:860px;">' +
      '<div style="font-size:48px;font-weight:800;color:#FDE047;margin-bottom:24px;">अपनी राय कमेंट में बताइए 💬</div>' +
      '<div style="display:inline-block;padding:28px 54px;border-radius:999px;background:linear-gradient(135deg,#F59E0B,#D97706);color:#0F172A;font-size:36px;font-weight:800;box-shadow:0 20px 50px rgba(245,158,11,0.45);transform:scale(' + (1 + Math.sin(p * Math.PI * 2) * 0.05).toFixed(3) + ');">🔔 SUBSCRIBE • Root Media Cloud</div></div>'
    );
  }

  var pages = [];
  for (var w = 0; w < WORDS.length; w += 5) {
    var sl = WORDS.slice(w, w + 5);
    pages.push({ start: sl[0].start, end: sl[sl.length - 1].end + 0.14, words: sl });
  }

  var lastPlate = "";
  var lastSegId = "";
  var lastPageIdx = -1;

  function renderCaptions(t) {
    var pIdx = -1;
    for (var i = 0; i < pages.length; i++) {
      if (t >= pages[i].start - 0.05 && t <= pages[i].end + 0.08) { pIdx = i; break; }
    }
    if (pIdx === -1) {
      if (lastPageIdx !== -1) { captionZone.innerHTML = ""; lastPageIdx = -1; }
      return;
    }
    var page = pages[pIdx];
    if (pIdx !== lastPageIdx) {
      lastPageIdx = pIdx;
      captionZone.innerHTML = page.words.map(function (word, idx) {
        return '<span class="cap-word' + (word.highlight ? " hi" : "") + '" id="cw-' + idx + '">' + word.word + "</span>";
      }).join("");
    }
    for (var j = 0; j < page.words.length; j++) {
      var el = document.getElementById("cw-" + j);
      if (el) {
        if (t >= page.words[j].start - 0.04) el.classList.add("spoken");
        else el.classList.remove("spoken");
      }
    }
  }

  function renderAt(t) {
    progressFill.style.width = ((Math.min(TOTAL, Math.max(0, t)) / TOTAL) * 100).toFixed(2) + "%";
    var curIdx = 0;
    for (var i = 0; i < SEGMENTS.length; i++) {
      if (t >= SEGMENTS[i].start) curIdx = i;
    }
    var curSeg = SEGMENTS[curIdx];
    var localT = Math.max(0, t - curSeg.start);
    var p = Math.max(0, Math.min(1, localT / Math.max(0.4, curSeg.duration)));

    if (curSeg.plate !== lastPlate) {
      lastPlate = curSeg.plate;
      plateBg.src = curSeg.plate;
    }
    // Continuous Ken Burns pan/zoom on thematic background plate
    var kbScale = 1.04 + p * 0.08;
    var kbX = Math.sin(t * 0.35) * 14;
    plateBg.style.transform = "translateX(" + kbX.toFixed(1) + "px) scale(" + kbScale.toFixed(4) + ")";

    drawThemeFX(t, curSeg.theme);

    if (curSeg.id !== lastSegId) {
      lastSegId = curSeg.id;
      themePill.textContent = curSeg.theme.toUpperCase() + " • " + (curIdx + 1 < 10 ? "0" : "") + (curIdx + 1) + "/" + SEGMENTS.length;
    }

    if (localT < 0.36) {
      var e = 1 - Math.pow(1 - localT / 0.36, 3);
      var dir = curIdx % 2 === 0 ? 1 : -1;
      sceneRoot.style.transform = "translateX(" + ((1 - e) * 58 * dir).toFixed(1) + "px) scale(" + (0.92 + 0.08 * e).toFixed(3) + ")";
      sceneRoot.style.opacity = e.toFixed(3);
    } else {
      sceneRoot.style.transform = "translateY(" + (Math.sin(localT * 2.1) * 7).toFixed(1) + "px) scale(" + (1 + 0.015 * Math.sin(localT * 2.4)).toFixed(4) + ")";
      sceneRoot.style.opacity = "1";
    }

    sceneRoot.innerHTML = renderSceneHTML(curSeg, p);
    renderCaptions(t);
  }

  var master = gsap.timeline({ paused: true, onUpdate: function () { renderAt(master.time()); } });
  master.to({}, { duration: TOTAL, ease: "none" });
  window.__timelines = window.__timelines || {};
  window.__timelines["chatgpt-god-v7-4"] = master;
  renderAt(0);
})();
