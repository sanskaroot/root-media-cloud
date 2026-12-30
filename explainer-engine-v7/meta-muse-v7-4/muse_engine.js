(function () {
  "use strict";

  var xhr = new XMLHttpRequest();
  xhr.open("GET", "reel_data.json", false);
  xhr.send(null);
  var DATA = JSON.parse(xhr.responseText);

  var TOTAL = DATA.total_duration;
  var SEGMENTS = DATA.segments;
  var WORDS = DATA.words;

  var canvas = document.getElementById("bg-canvas");
  var ctx = canvas.getContext("2d");
  var progressFill = document.getElementById("progress-fill");
  var brandHandle = document.getElementById("brand-handle");
  var scenePill = document.getElementById("scene-pill");
  var sceneRoot = document.getElementById("scene-root");
  var captionZone = document.getElementById("caption-zone");

  var MOODS = {
    dawn: { top: "#FFF7ED", bot: "#FFEDD5", dark: false, accent: "#EA580C" },
    frost: { top: "#EDF4FB", bot: "#DCEAFB", dark: false, accent: "#2563EB" },
    indigo: { top: "#EEF2FF", bot: "#C7D2FE", dark: false, accent: "#4F46E5" },
    sky: { top: "#F0F9FF", bot: "#BAE6FD", dark: false, accent: "#0284C7" },
    mint: { top: "#ECFDF5", bot: "#D1FAE5", dark: false, accent: "#059669" },
    midnight: { top: "#0B1120", bot: "#1E293B", dark: true, accent: "#38BDF8" },
    amber: { top: "#FFFBEB", bot: "#FDE68A", dark: false, accent: "#D97706" },
    crimson: { top: "#1F1218", bot: "#3B0A16", dark: true, accent: "#F87171" },
  };

  var orbs = [];
  for (var i = 0; i < 18; i++) {
    var s = (i * 9301 + 49297) % 233280;
    orbs.push({
      x: 70 + (s / 233280) * 940,
      y: 120 + (((s * 7 + 13) % 233280) / 233280) * 1680,
      r: 55 + (i % 5) * 32,
      vy: 60 + (i % 4) * 24,
      ph: i * 0.7,
    });
  }

  function drawBackdrop(t, moodName) {
    var m = MOODS[moodName] || MOODS.frost;
    var bg = ctx.createLinearGradient(0, 0, 0, 1920);
    bg.addColorStop(0, m.top);
    bg.addColorStop(1, m.bot);
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, 1080, 1920);

    // Moving light sweep
    var sweepY = ((t * 170) % 2400) - 300;
    var sw = ctx.createLinearGradient(0, sweepY - 240, 1080, sweepY + 240);
    sw.addColorStop(0, "rgba(255,255,255,0)");
    sw.addColorStop(0.5, m.dark ? "rgba(56,189,248,0.14)" : "rgba(255,255,255,0.45)");
    sw.addColorStop(1, "rgba(255,255,255,0)");
    ctx.fillStyle = sw;
    ctx.fillRect(0, 0, 1080, 1920);

    // Subtle moving grid
    ctx.fillStyle = m.dark ? "rgba(148,163,184,0.14)" : "rgba(37,99,235,0.10)";
    var offY = (t * 42) % 72;
    for (var gx = 36; gx < 1080; gx += 72) {
      for (var gy = offY; gy < 1920; gy += 72) {
        ctx.beginPath();
        ctx.arc(gx, gy, 2.5, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    // Floating translucent orbs
    for (var j = 0; j < orbs.length; j++) {
      var o = orbs[j];
      var y = (o.y - t * o.vy) % 2200;
      if (y < -180) y += 2200;
      var x = o.x + Math.sin(t * 1.1 + o.ph) * 48;
      var g = ctx.createRadialGradient(x - o.r * 0.3, y - o.r * 0.3, o.r * 0.1, x, y, o.r);
      if (m.dark) {
        g.addColorStop(0, "rgba(56,189,248,0.22)");
        g.addColorStop(1, "rgba(15,23,42,0)");
      } else {
        g.addColorStop(0, "rgba(255,255,255,0.85)");
        g.addColorStop(1, "rgba(255,255,255,0)");
      }
      ctx.fillStyle = g;
      ctx.beginPath();
      ctx.arc(x, y, o.r, 0, Math.PI * 2);
      ctx.fill();
    }

    brandHandle.style.color = m.dark ? "rgba(248,250,252,0.70)" : "rgba(15,23,42,0.62)";
    progressFill.style.background = m.accent;
  }

  function renderSceneHTML(seg, p) {
    var s = seg.scene;

    if (s === "dawn_inbox") {
      var sorted = Math.min(100, Math.round(p * 125));
      return (
        '<div style="width:900px;text-align:center;">' +
        '<div style="font-size:30px;font-weight:800;color:#EA580C;letter-spacing:.08em;">07:00 AM • AUTO-ORGANIZED</div>' +
        '<div style="margin:26px auto;width:780px;background:#fff;border-radius:36px;padding:38px;box-shadow:0 30px 70px rgba(234,88,12,.16);text-align:left;">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;">' +
        '<span style="font-size:34px;font-weight:800;color:#0F172A;">📥 Smart Inbox</span>' +
        '<span style="background:#DCFCE7;color:#15803D;padding:8px 20px;border-radius:999px;font-size:22px;font-weight:800;">' + sorted + '% SORTED</span></div>' +
        '<div style="padding:20px;border-radius:20px;background:#F8FAFC;margin-bottom:14px;font-size:26px;font-weight:700;color:#334155;">✔ Client Pitch Deck — Replied</div>' +
        '<div style="padding:20px;border-radius:20px;background:#F8FAFC;margin-bottom:14px;font-size:26px;font-weight:700;color:#334155;">✔ Flight Receipt — Archived</div>' +
        '<div style="padding:20px;border-radius:20px;background:#EFF6FF;border:2px solid #93C5FD;font-size:26px;font-weight:800;color:#1D4ED8;">⚡ 18 Spam Emails Cleared</div>' +
        '</div></div>'
      );
    }

    if (s === "split_calendar_flight") {
      return (
        '<div style="width:880px;display:flex;flex-direction:column;gap:28px;">' +
        '<div style="background:#fff;border-radius:32px;padding:34px;box-shadow:0 22px 50px rgba(15,23,42,.10);transform:translateX(' + ((1 - Math.min(1, p * 2)) * -40).toFixed(1) + 'px);">' +
        '<div style="font-size:24px;font-weight:800;color:#2563EB;">📅 TODAY\'S SCHEDULE</div>' +
        '<div style="display:flex;gap:16px;margin-top:16px;">' +
        '<div style="flex:1;background:#EFF6FF;padding:18px;border-radius:18px;font-size:24px;font-weight:700;">10:00 Team Sync ✔</div>' +
        '<div style="flex:1;background:#ECFDF5;padding:18px;border-radius:18px;font-size:24px;font-weight:700;color:#047857;">03:00 Review ✔</div></div></div>' +
        '<div style="background:#0F172A;color:#fff;border-radius:32px;padding:36px;box-shadow:0 26px 56px rgba(15,23,42,.24);transform:translateX(' + ((1 - Math.min(1, p * 2)) * 40).toFixed(1) + 'px);">' +
        '<div style="font-size:24px;font-weight:700;color:#38BDF8;">✈️ TRAVEL TICKETS FOUND</div>' +
        '<div style="display:flex;justify-content:space-between;align-items:center;margin-top:16px;font-size:44px;font-weight:800;">' +
        '<span>BOM</span><span style="color:#60A5FA;font-size:30px;">━━━━ ✈️ ━━━━</span><span>DEL</span></div>' +
        '<div style="margin-top:12px;font-size:24px;color:#94A3B8;">Best Fare Locked • ₹4,890</div></div></div>'
      );
    }

    if (s === "kinetic_not_you") {
      var w = Math.round(Math.min(1, p * 2.2) * 340);
      return (
        '<div style="text-align:center;width:900px;">' +
        '<div style="position:relative;display:inline-block;font-size:74px;font-weight:800;color:#64748B;">आपने खुद किया?' +
        '<svg style="position:absolute;left:-10px;top:52%;width:calc(100% + 20px);height:20px;" viewBox="0 0 340 20">' +
        '<line x1="0" y1="10" x2="' + w + '" y2="10" stroke="#EF4444" stroke-width="11" stroke-linecap="round"/></svg></div>' +
        '<div style="margin-top:46px;display:inline-block;padding:34px 60px;border-radius:32px;background:#2563EB;color:#fff;font-size:70px;font-weight:800;box-shadow:0 28px 60px rgba(37,99,235,.35);transform:scale(' + (0.9 + Math.min(1, p * 2) * 0.14).toFixed(3) + ');">AI DID IT! 🤖</div></div>'
      );
    }

    if (s === "brand_meta_muse") {
      return (
        '<div style="text-align:center;width:880px;">' +
        '<svg width="240" height="140" viewBox="0 0 240 140" style="margin-bottom:20px;">' +
        '<path d="M55,70 C55,30 105,30 120,70 C135,110 185,110 185,70 C185,30 135,30 120,70 C105,110 55,110 55,70 Z" fill="none" stroke="#4F46E5" stroke-width="16" stroke-dasharray="520" stroke-dashoffset="' + Math.round((1 - Math.min(1, p * 1.6)) * 520) + '"/></svg>' +
        '<div style="font-size:88px;font-weight:800;color:#1E1B4B;letter-spacing:-0.03em;">META MUSE</div>' +
        '<div style="margin-top:18px;display:inline-flex;gap:14px;">' +
        '<span style="background:#fff;padding:12px 26px;border-radius:999px;font-size:24px;font-weight:800;color:#4F46E5;">PERSONAL AI AGENT</span>' +
        '<span style="background:#4F46E5;padding:12px 26px;border-radius:999px;font-size:24px;font-weight:800;color:#fff;">DEC 2026</span></div></div>'
      );
    }

    if (s === "duel_chat_vs_agent") {
      return (
        '<div style="display:flex;gap:24px;width:920px;align-items:stretch;">' +
        '<div style="flex:1;background:rgba(255,255,255,.72);border:2px solid #CBD5E1;border-radius:34px;padding:38px;text-align:center;">' +
        '<div style="font-size:56px;">💬</div><div style="font-size:36px;font-weight:800;color:#475569;margin-top:12px;">Chatbot</div>' +
        '<div style="font-size:26px;color:#64748B;margin-top:16px;">सिर्फ़ टेक्स्ट में जवाब देता है</div></div>' +
        '<div style="flex:1;background:#0F172A;border:3px solid #2563EB;border-radius:34px;padding:38px;text-align:center;color:#fff;transform:scale(' + (1 + Math.sin(p * Math.PI) * 0.05).toFixed(3) + ');">' +
        '<div style="font-size:56px;">⚡</div><div style="font-size:36px;font-weight:800;color:#60A5FA;margin-top:12px;">Meta Muse</div>' +
        '<div style="font-size:26px;color:#E2E8F0;margin-top:16px;">खुद जाकर काम पूरा करता है ✔</div></div></div>'
      );
    }

    if (s === "travel_map_budget") {
      var budget = Math.round(p * 18450);
      return (
        '<div style="width:860px;background:#fff;border-radius:40px;padding:42px;box-shadow:0 30px 68px rgba(2,132,199,.18);">' +
        '<div style="font-size:26px;font-weight:800;color:#0284C7;">📍 NEXT MONTH: NEW DELHI</div>' +
        '<svg width="760" height="220" viewBox="0 0 760 220" style="margin:20px 0;">' +
        '<path d="M80,170 Q380,20 670,130" fill="none" stroke="#BAE6FD" stroke-width="8" stroke-dasharray="12 10"/>' +
        '<path d="M80,170 Q380,20 670,130" fill="none" stroke="#0284C7" stroke-width="8" stroke-dasharray="680" stroke-dashoffset="' + Math.round((1 - Math.min(1, p * 1.4)) * 680) + '"/>' +
        '<circle cx="80" cy="170" r="18" fill="#0F172A"/><circle cx="670" cy="130" r="22" fill="#EF4444"/>' +
        '<text x="670" y="96" text-anchor="middle" font-size="24" font-weight="800" fill="#0F172A">DELHI</text></svg>' +
        '<div style="display:flex;justify-content:space-between;background:#F0F9FF;padding:24px 30px;border-radius:24px;">' +
        '<span style="font-size:28px;font-weight:700;color:#0369A1;">Total Trip Budget</span>' +
        '<span style="font-size:40px;font-weight:800;color:#0F172A;">₹' + budget.toLocaleString("en-IN") + '</span></div></div>'
      );
    }

    if (s === "browser_tabs_cascade") {
      var tab = p < 0.33 ? 0 : p < 0.66 ? 1 : 2;
      var sites = [
        ["✈️ SkyScanner Compare", "₹4,890 Non-stop"],
        ["🏨 Hotel Taj & Connaught", "₹9,200 • 4.6★"],
        ["📝 Final Itinerary PDF", "Ready to Approve ✔"]
      ];
      var out = '<div style="width:840px;position:relative;">';
      for (var tIdx = 0; tIdx < 3; tIdx++) {
        var active = tIdx === tab;
        out += '<div style="background:' + (active ? "#2563EB" : "#fff") + ';color:' + (active ? "#fff" : "#0F172A") + ';padding:34px 40px;border-radius:28px;margin-bottom:20px;box-shadow:0 18px 40px rgba(15,23,42,.10);display:flex;justify-content:space-between;align-items:center;transform:scale(' + (active ? "1.04" : "0.97") + ');">' +
          '<span style="font-size:32px;font-weight:800;">' + sites[tIdx][0] + '</span>' +
          '<span style="font-size:26px;font-weight:700;">' + sites[tIdx][1] + '</span></div>';
      }
      return out + '</div>';
    }

    if (s === "bento_4_apps") {
      var apps = [
        ["📧", "Email", "Auto-Sort & Reply"],
        ["📅", "Calendar", "Smart Scheduling"],
        ["🛒", "Shopping", "Compare & Cart"],
        ["📄", "Documents", "Draft & Format"]
      ];
      var litCount = Math.min(4, 1 + Math.floor(p * 4));
      var g = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;width:860px;">';
      for (var a = 0; a < 4; a++) {
        var on = a < litCount;
        g += '<div style="background:' + (on ? "#fff" : "rgba(255,255,255,0.6)") + ';border:3px solid ' + (on ? "#10B981" : "#E2E8F0") + ';border-radius:32px;padding:38px;text-align:center;box-shadow:0 18px 40px rgba(16,185,129,.12);">' +
          '<div style="font-size:58px;">' + apps[a][0] + '</div>' +
          '<div style="font-size:32px;font-weight:800;color:#0F172A;margin-top:12px;">' + apps[a][1] + '</div>' +
          '<div style="font-size:22px;font-weight:700;color:#059669;margin-top:6px;">' + apps[a][2] + '</div></div>';
      }
      return g + '</div>';
    }

    if (s === "sleeping_phone_cloud") {
      var pct = Math.min(100, 25 + Math.round(p * 75));
      return (
        '<div style="text-align:center;color:#fff;">' +
        '<div style="width:280px;height:480px;margin:0 auto;border-radius:48px;border:6px solid #334155;background:#0F172A;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 0 70px rgba(56,189,248,.25);">' +
        '<div style="font-size:56px;">🌙</div><div style="font-size:26px;color:#94A3B8;margin-top:12px;">Phone Locked</div>' +
        '<div style="margin-top:26px;padding:12px 24px;border-radius:999px;background:#0284C7;font-size:24px;font-weight:800;">CLOUD: ' + pct + '%</div></div>' +
        '<div style="font-size:34px;font-weight:800;color:#38BDF8;margin-top:28px;">Background Tasks Keep Running ⚡</div></div>'
      );
    }

    if (s === "secure_vm_shield") {
      return (
        '<div style="width:880px;text-align:center;color:#fff;">' +
        '<div style="background:#1E293B;border:3px solid #38BDF8;border-radius:34px;padding:40px;box-shadow:0 0 80px rgba(56,189,248,.28);transform:rotateX(10deg) scale(' + (0.96 + p * 0.06).toFixed(3) + ');">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;">' +
        '<span style="font-family:monospace;font-size:26px;color:#38BDF8;">🖥️ MUSE SECURE VM</span>' +
        '<span style="background:#065F46;color:#34D399;padding:8px 18px;border-radius:999px;font-size:20px;font-weight:800;">ISOLATED SANDBOX 🛡️</span></div>' +
        '<div style="background:#0F172A;border-radius:20px;padding:28px;font-family:monospace;font-size:24px;text-align:left;line-height:1.7;color:#E2E8F0;">' +
        '<div>&gt; Booting Virtual Computer... <span style="color:#34D399;">[OK]</span></div>' +
        '<div>&gt; Encrypted Browser Ready... <span style="color:#34D399;">[OK]</span></div>' +
        '<div>&gt; Multi-Step Agent Active... <span style="color:#38BDF8;">RUNNING</span></div></div></div></div>'
      );
    }

    if (s === "os_browser_steps") {
      var step = p < 0.33 ? 1 : p < 0.66 ? 2 : 3;
      return (
        '<div style="width:860px;background:#fff;border-radius:34px;padding:38px;box-shadow:0 26px 60px rgba(2,132,199,.18);">' +
        '<div style="background:#F1F5F9;padding:16px 24px;border-radius:16px;font-family:monospace;font-size:24px;color:#334155;margin-bottom:24px;">🔒 https://muse-vm.browser/workflow</div>' +
        '<div style="display:flex;flex-direction:column;gap:16px;">' +
        '<div style="padding:22px;border-radius:18px;background:#EFF6FF;font-size:28px;font-weight:800;color:#1D4ED8;">Step 1: Search & Filter Options ✔</div>' +
        '<div style="padding:22px;border-radius:18px;background:' + (step >= 2 ? "#EFF6FF" : "#F8FAFC") + ';font-size:28px;font-weight:800;color:' + (step >= 2 ? "#1D4ED8" : "#94A3B8") + ';">Step 2: Cross-Check Constraints ' + (step >= 2 ? "✔" : "...") + '</div>' +
        '<div style="padding:22px;border-radius:18px;background:' + (step >= 3 ? "#ECFDF5" : "#F8FAFC") + ';font-size:28px;font-weight:800;color:' + (step >= 3 ? "#047857" : "#94A3B8") + ';">Step 3: Compile Final Result ' + (step >= 3 ? "✔" : "...") + '</div></div></div>'
      );
    }

    if (s === "muse_spark_core") {
      var rot = (p * 180).toFixed(1);
      return (
        '<div style="text-align:center;">' +
        '<svg width="420" height="420" viewBox="0 0 420 420">' +
        '<circle cx="210" cy="210" r="160" fill="none" stroke="#818CF8" stroke-width="5" stroke-dasharray="16 12"/>' +
        '<g transform="rotate(' + rot + ' 210 210)">' +
        '<polygon points="210,30 245,175 390,210 245,245 210,390 175,245 30,210 175,175" fill="#4F46E5"/></g>' +
        '<circle cx="210" cy="210" r="68" fill="#fff"/>' +
        '<text x="210" y="220" text-anchor="middle" font-size="26" font-weight="800" fill="#1E1B4B">SPARK</text></svg>' +
        '<div style="font-size:52px;font-weight:800;color:#1E1B4B;">MUSE SPARK AI</div></div>'
      );
    }

    if (s === "privacy_warning_radar") {
      return (
        '<div style="text-align:center;width:860px;">' +
        '<div style="display:inline-block;padding:18px 36px;border-radius:999px;background:#EF4444;color:#fff;font-size:32px;font-weight:800;margin-bottom:28px;">⚠️ STOP &amp; THINK</div>' +
        '<div style="display:flex;justify-content:center;gap:22px;margin-bottom:28px;">' +
        '<div style="background:#fff;padding:24px;border-radius:24px;font-size:30px;font-weight:800;">📧 Email</div>' +
        '<div style="background:#fff;padding:24px;border-radius:24px;font-size:30px;font-weight:800;">📅 Calendar</div>' +
        '<div style="background:#fff;padding:24px;border-radius:24px;font-size:30px;font-weight:800;">📱 Social</div></div>' +
        '<div style="font-size:40px;font-weight:800;color:#92400E;">सब कुछ एक AI के पास?</div></div>'
      );
    }

    if (s === "giant_privacy_lock") {
      return (
        '<div style="text-align:center;color:#fff;">' +
        '<div style="font-size:130px;transform:scale(' + (1 + Math.sin(p * Math.PI) * 0.12).toFixed(3) + ');">🔐</div>' +
        '<div style="font-size:78px;font-weight:800;color:#FCA5A5;margin-top:16px;">PRIVACY?</div>' +
        '<div style="font-size:34px;color:#FECACA;margin-top:12px;">आपकी निजी ज़िंदगी की सुरक्षा?</div></div>'
      );
    }

    if (s === "permission_toggles") {
      var askOn = p > 0.45;
      return (
        '<div style="width:840px;background:#fff;border-radius:36px;padding:42px;box-shadow:0 26px 60px rgba(5,150,105,.16);">' +
        '<div style="font-size:28px;font-weight:800;color:#059669;margin-bottom:24px;">🎛️ USER PERMISSION CONTROLS</div>' +
        '<div style="display:flex;justify-content:space-between;align-items:center;padding:22px;background:#F8FAFC;border-radius:20px;margin-bottom:16px;">' +
        '<span style="font-size:30px;font-weight:700;">📧 Read Emails</span><span style="background:#10B981;color:#fff;padding:8px 22px;border-radius:999px;font-weight:800;font-size:22px;">ALLOWED</span></div>' +
        '<div style="display:flex;justify-content:space-between;align-items:center;padding:22px;background:#FFFBEB;border:2px solid #F59E0B;border-radius:20px;">' +
        '<span style="font-size:30px;font-weight:700;">💳 Send / Purchase</span><span style="background:' + (askOn ? "#2563EB" : "#F59E0B") + ';color:#fff;padding:8px 22px;border-radius:999px;font-weight:800;font-size:22px;">' + (askOn ? "ASK USER FIRST 🔒" : "VERIFYING...") + '</span></div></div>'
      );
    }

    if (s === "power_vs_control_scale") {
      return (
        '<div style="width:860px;display:flex;gap:24px;">' +
        '<div style="flex:1;background:#fff;border-radius:34px;padding:40px;text-align:center;box-shadow:0 20px 44px rgba(0,0,0,.08);">' +
        '<div style="font-size:64px;">⚡</div><div style="font-size:36px;font-weight:800;color:#D97706;margin-top:12px;">AI Power</div>' +
        '<div style="height:16px;background:#FDE68A;border-radius:999px;margin-top:20px;overflow:hidden;"><div style="height:100%;width:' + Math.round(60 + p * 35) + '%;background:#D97706;"></div></div></div>' +
        '<div style="flex:1;background:#fff;border-radius:34px;padding:40px;text-align:center;box-shadow:0 20px 44px rgba(0,0,0,.08);">' +
        '<div style="font-size:64px;">🛡️</div><div style="font-size:36px;font-weight:800;color:#059669;margin-top:12px;">Your Control</div>' +
        '<div style="height:16px;background:#D1FAE5;border-radius:999px;margin-top:20px;overflow:hidden;"><div style="height:100%;width:' + Math.round(60 + p * 35) + '%;background:#059669;"></div></div></div></div>'
      );
    }

    if (s === "human_vs_ai_faceoff") {
      return (
        '<div style="text-align:center;width:880px;">' +
        '<div style="display:flex;justify-content:center;align-items:center;gap:32px;font-size:48px;font-weight:800;">' +
        '<div style="background:#fff;padding:34px 44px;border-radius:32px;color:#0F172A;box-shadow:0 20px 44px rgba(0,0,0,.1);">🧑 इंसान</div>' +
        '<div style="color:#4F46E5;">VS</div>' +
        '<div style="background:#4F46E5;padding:34px 44px;border-radius:32px;color:#fff;box-shadow:0 20px 44px rgba(79,70,229,.3);">🤖 AI</div></div>' +
        '<div style="margin-top:34px;font-size:36px;font-weight:800;color:#1E1B4B;">COMMENT YOUR OPINION 💬</div></div>'
      );
    }

    return (
      '<div style="text-align:center;width:860px;">' +
      '<div style="font-size:28px;font-weight:800;color:#2563EB;margin-bottom:16px;">AVAILABLE IN INDIA ON iOS</div>' +
      '<div style="font-size:66px;font-weight:800;color:#0F172A;">Suraj Singh</div>' +
      '<div style="margin-top:30px;display:inline-block;padding:28px 54px;border-radius:999px;background:#2563EB;color:#fff;font-size:34px;font-weight:800;box-shadow:0 24px 50px rgba(37,99,235,.35);transform:scale(' + (1 + Math.sin(p * Math.PI * 2) * 0.05).toFixed(3) + ');">🔔 SUBSCRIBE TO SURAJ SINGH</div></div>'
    );
  }

  var pages = [];
  for (var w = 0; w < WORDS.length; w += 5) {
    var sl = WORDS.slice(w, w + 5);
    pages.push({ start: sl[0].start, end: sl[sl.length - 1].end + 0.14, words: sl });
  }

  var lastSegId = "";
  var lastPageIdx = -1;

  function renderCaptions(t, isDark) {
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
        el.style.color = page.words[j].highlight ? (isDark ? "#FBBF24" : "#2563EB") : (isDark ? "#F8FAFC" : "#0F172A");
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
    var mood = MOODS[curSeg.mood] || MOODS.frost;

    drawBackdrop(t, curSeg.mood);
    if (curSeg.id !== lastSegId) {
      lastSegId = curSeg.id;
      scenePill.textContent = "SCENE " + (curIdx + 1 < 10 ? "0" : "") + (curIdx + 1) + " / " + SEGMENTS.length;
    }

    // Crisp entry transition per bespoke scene
    if (localT < 0.36) {
      var e = 1 - Math.pow(1 - localT / 0.36, 3);
      var dir = curIdx % 2 === 0 ? 1 : -1;
      sceneRoot.style.transform = "translateX(" + ((1 - e) * 60 * dir).toFixed(1) + "px) scale(" + (0.92 + 0.08 * e).toFixed(3) + ")";
      sceneRoot.style.opacity = e.toFixed(3);
    } else {
      sceneRoot.style.transform = "translateY(" + (Math.sin(localT * 2.2) * 8).toFixed(1) + "px) scale(" + (1 + 0.015 * Math.sin(localT * 2.5)).toFixed(4) + ")";
      sceneRoot.style.opacity = "1";
    }

    sceneRoot.innerHTML = renderSceneHTML(curSeg, p);
    renderCaptions(t, mood.dark);
  }

  var master = gsap.timeline({ paused: true, onUpdate: function () { renderAt(master.time()); } });
  master.to({}, { duration: TOTAL, ease: "none" });
  window.__timelines = window.__timelines || {};
  window.__timelines["meta-muse-v7-4"] = master;
  renderAt(0);
})();
