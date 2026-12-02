(function () {
  'use strict';

  function getDeckKey() {
    if (window.DECK_KEY) return window.DECK_KEY;
    var path = (window.location && window.location.pathname) ? window.location.pathname.toLowerCase() : '';
    if (path.indexOf('00-program') !== -1) return '00-program';
    if (path.indexOf('01-group') !== -1) return '01-group';
    if (path.indexOf('02-individual') !== -1) return '02-individual';
    if (path.indexOf('03-top-program') !== -1) return '03-top-program';
    if (path.indexOf('04-consolation') !== -1) return '04-consolation';
    if (path.indexOf('05-official-results') !== -1 || path.indexOf('05-results') !== -1) return '05-results';
    if (path.indexOf('special-awards') !== -1 || path.indexOf('tb-summit') !== -1) return 'tb-01-special-awards';
    if (path.indexOf('08-years-of-service') !== -1 || path.indexOf('years-of-service') !== -1) return 'chw-08-years-of-service-awards';
    return 'default';
  }

  function loadSlides() {
    var initial = (window.SLIDES_DATA && Array.isArray(window.SLIDES_DATA)) ? window.SLIDES_DATA : [];
    try {
      if (typeof window !== 'undefined' && window.localStorage) {
        var key = 'davnor_deck_' + getDeckKey();
        var saved = window.localStorage.getItem(key);
        if (saved) {
          var parsed = JSON.parse(saved);
          if (Array.isArray(parsed) && parsed.length > 0) {
            // Self-heal any subtitle that was corrupted by joined citations from earlier admin bug
            var changed = false;
            parsed.forEach(function (s) {
              if (Array.isArray(s.citations) && s.citations.length > 0 && typeof s.subtitle === 'string') {
                var joined = s.citations.join(' | ');
                if (s.subtitle === joined) {
                  var orig = initial.find(function (x) { return x.id === s.id; });
                  if (orig && orig.subtitle && orig.subtitle !== joined) {
                    s.subtitle = orig.subtitle;
                    changed = true;
                  }
                }
              }
            });
            if (changed) {
              try { window.localStorage.setItem(key, JSON.stringify(parsed)); } catch (e) {}
            }
            return parsed;
          }
        }
      }
    } catch (e) {
      console.warn('Could not load custom slides from localStorage:', e);
    }
    return initial;
  }

  var slides = loadSlides();
  var currentIndex = 0;
  var isDrawerOpen = false;
  var isSoundEnabled = false;
  var isPetalsActive = true;
  var audioCtx = null;
  var particles = [];
  var confettiParticles = [];
  var isControlsLockedHidden = false;
  var controlsTimeout = null;
  var isHoveringControls = false;
  var isIframe = (function () {
    try {
      return (typeof window !== 'undefined' && window.self !== window.top);
    } catch (e) {
      return true;
    }
  })();
  var isProjectorMode = isIframe || (typeof window !== 'undefined' && window.location && typeof window.location.search === 'string' && (window.location.search.indexOf('mode=projector') !== -1 || window.location.search.indexOf('mode=preview') !== -1));
  var projectorBc = null;
  var isHandlingRemoteSync = false;

  function initAudio() {
    if (!audioCtx && (window.AudioContext || window.webkitAudioContext)) {
      var AudioConstructor = window.AudioContext || window.webkitAudioContext;
      audioCtx = new AudioConstructor();
    }
    if (audioCtx && audioCtx.state === 'suspended') {
      audioCtx.resume();
    }
  }

  function playChime() {
    if (!isSoundEnabled) return;
    try {
      initAudio();
      if (!audioCtx) return;

      var now = audioCtx.currentTime;
      var notes = [587.33, 880.00, 1174.66]; // D5, A5, D6 harmonic chime
      notes.forEach(function (freq, i) {
        var osc = audioCtx.createOscillator();
        var gain = audioCtx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(freq, now + i * 0.08);

        gain.gain.setValueAtTime(0, now + i * 0.08);
        gain.gain.linearRampToValueAtTime(0.18, now + i * 0.08 + 0.02);
        gain.gain.exponentialRampToValueAtTime(0.0001, now + i * 0.08 + 1.2);

        osc.connect(gain);
        gain.connect(audioCtx.destination);

        osc.start(now + i * 0.08);
        osc.stop(now + i * 0.08 + 1.3);
      });
    } catch (e) {
      // Audio playback fails silently if restricted
    }
  }

  function getCurrentIndex() {
    return currentIndex;
  }

  function goToSlide(index) {
    if (slides.length === 0) return;
    var target = Math.max(0, Math.min(index, slides.length - 1));
    var changed = (target !== currentIndex);
    currentIndex = target;

    renderCurrentSlide();
    updateControls();

    if (window.location && window.history && window.history.replaceState) {
      try {
        window.history.replaceState(null, '', '#' + target);
      } catch (e) {}
    }

    if (changed) {
      playChime();
      if (projectorBc && !isHandlingRemoteSync) {
        try {
          projectorBc.postMessage({
            action: 'GOTO_SLIDE',
            slideIndex: currentIndex,
            deckKey: getDeckKey(),
            timestamp: Date.now()
          });
        } catch (e) {}
      }
    }
  }

  function next() {
    goToSlide(currentIndex + 1);
  }

  function prev() {
    goToSlide(currentIndex - 1);
  }

  function toggleFullscreen() {
    if (!document.fullscreenElement) {
      if (document.documentElement.requestFullscreen) {
        document.documentElement.requestFullscreen();
      }
    } else {
      if (document.exitFullscreen) {
        document.exitFullscreen();
      }
    }
  }

  function openPresenterView(e) {
    if (e && e.preventDefault) {
      e.preventDefault();
    }
    var targetUrl = 'presenter.html#' + currentIndex;
    var win = null;
    try {
      win = window.open(targetUrl, '_blank');
      if (win && win.focus) {
        win.focus();
      }
    } catch (err) {
      if (typeof window !== 'undefined' && window.location) {
        window.location.href = targetUrl;
      }
    }
    return win;
  }

  function toggleDrawer(forceState) {
    var modal = document.getElementById('drawerModal');
    if (!modal) return;

    if (typeof forceState === 'boolean') {
      isDrawerOpen = forceState;
    } else {
      isDrawerOpen = !isDrawerOpen;
    }

    if (isDrawerOpen) {
      clearTimeout(controlsTimeout);
      if (document.body) document.body.classList.remove('controls-hidden');
      modal.classList.add('open');
      renderDrawerGrid();

      var header = modal.querySelector('.drawer-header');
      if (header && !header.querySelector('.drawer-admin-btn')) {
        var adminLink = document.createElement('a');
        adminLink.className = 'drawer-admin-btn';
        adminLink.href = '../admin/index.html';
        adminLink.target = '_blank';
        adminLink.innerHTML = '⚙️ Edit in Admin';
        adminLink.style.cssText = 'background: rgba(216,27,96,0.1); color: var(--pink-primary); border: 1px solid rgba(216,27,96,0.3); padding: 6px 14px; border-radius: 20px; font-size: 0.82rem; font-weight: 700; text-decoration: none; margin-left: 10px; display: inline-flex; align-items: center; gap: 6px;';
        var closeBtn = header.querySelector('.drawer-close-btn');
        if (closeBtn) {
          header.insertBefore(adminLink, closeBtn);
        } else {
          header.appendChild(adminLink);
        }
      }

      var input = document.getElementById('drawerSearch');
      if (input) {
        input.value = '';
        setTimeout(function () { input.focus(); }, 100);
      }
    } else {
      modal.classList.remove('open');
      resetControlsTimeout();
    }
  }

  function toggleSound() {
    isSoundEnabled = !isSoundEnabled;
    if (isSoundEnabled) {
      initAudio();
      playChime();
    }
    updateSoundBtn();
  }

  function updateSoundBtn() {
    var btn = document.getElementById('soundToggleBtn');
    if (!btn) return;
    btn.innerHTML = isSoundEnabled
      ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"></path></svg>'
      : '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon><line x1="23" y1="9" x2="17" y2="15"></line><line x1="17" y1="9" x2="23" y2="15"></line></svg>';
  }

  function resetControlsTimeout() {
    if (isControlsLockedHidden) return;
    if (document.body) {
      document.body.classList.remove('controls-hidden');
    }
    clearTimeout(controlsTimeout);
    controlsTimeout = setTimeout(function () {
      if (!isDrawerOpen && !isHoveringControls && document.body) {
        document.body.classList.add('controls-hidden');
      }
    }, 2800);
  }

  function toggleControls(forceState) {
    if (typeof forceState === 'boolean') {
      isControlsLockedHidden = !forceState;
    } else {
      isControlsLockedHidden = !isControlsLockedHidden;
    }

    if (isControlsLockedHidden) {
      clearTimeout(controlsTimeout);
      if (document.body) {
        document.body.classList.add('controls-hidden');
      }
    } else {
      resetControlsTimeout();
    }
    updateHideControlsBtn();
  }

  function updateHideControlsBtn() {
    var btn = document.getElementById('hideControlsBtn');
    if (!btn) return;
    btn.setAttribute('title', isControlsLockedHidden ? 'Show Controls (H)' : 'Hide Controls for LED Stage (H)');
  }

  function injectHideButton() {
    var bar = document.getElementById('controlBar');
    if (!bar || document.getElementById('hideControlsBtn')) return;
    var btn = document.createElement('button');
    btn.id = 'hideControlsBtn';
    btn.className = 'control-btn';
    btn.setAttribute('title', 'Hide Controls for LED Stage (H)');
    btn.setAttribute('aria-label', 'Hide Controls');
    btn.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"></path><line x1="1" y1="1" x2="23" y2="23"></line></svg>';
    btn.onclick = function (e) {
      e.stopPropagation();
      toggleControls(false); // hides controls
    };
    bar.appendChild(btn);
  }

  function getLogosHtml() {
    var logos = window.OFFICIAL_LOGOS;
    if (!logos || !Array.isArray(logos) || logos.length === 0) {
      return '';
    }
    return [
      '<div class="official-logos-bar">',
      logos.map(function (src) {
        return '<img src="' + escapeHtml(src) + '" alt="Official Logo" class="official-logo-img" onerror="if(!this.dataset.retried){this.dataset.retried=1;this.src=this.src.indexOf(\'../\')!==-1?this.src.replace(\'../\',\'\'):\'../\'+this.src;}else{this.style.display=\'none\';}" />';
      }).join(''),
      '</div>'
    ].join('');
  }

  function findLguLogo(text) {
    if (!text || typeof text !== 'string') return null;
    var upper = text.toUpperCase().trim();
    if (upper.indexOf('ASUNCION') !== -1) return { png: 'asuncion.png', jfif: 'Asuncion.jfif' };
    if (upper.indexOf('CARMEN') !== -1) return { png: 'carmen.png', jfif: 'Carmen.png' };
    if (upper.indexOf('DUJALI') !== -1 || upper.indexOf('DUALI') !== -1) return { png: 'dujali.png', jfif: 'Braulio_E._Duali_Municipal.png' };
    if (upper.indexOf('KAPALONG') !== -1) return { png: 'kapalong.png', jfif: 'kapalong.jfif' };
    if (upper.indexOf('NEW CORELLA') !== -1) return { png: 'new-corella.png', jfif: 'new corella.jfif' };
    if (upper.indexOf('PANABO') !== -1) return { png: 'panabo.png', jfif: 'panabo.jfif' };
    if (upper.indexOf('SAWATA') !== -1) return { png: 'sawata.png', jfif: 'sawata.jfif' };
    if (upper.indexOf('SANTO TOMAS') !== -1 || upper.indexOf('STO. TOMAS') !== -1 || upper.indexOf('STO TOMAS') !== -1) return { png: 'sto-tomas.png', jfif: 'Sto tomas.jfif' };
    if (upper.indexOf('TAGUM') !== -1) return { png: 'tagum.png', jfif: 'tagum City.png' };
    if (upper.indexOf('TALAINGOD') !== -1) return { png: 'talaingod.png', jfif: 'Talaingod.jfif' };
    if (upper.indexOf('SAMAL') !== -1 || upper.indexOf('IGACOS') !== -1) return { png: 'igacos.png', jfif: 'igacos.jfif' };
    return null;
  }

  function isOnlyLguSlide(s) {
    if (!s || s.type !== 'awardee') return false;
    var title = (s.title || '').trim().toUpperCase();
    if (!findLguLogo(title)) return false;

    // Disqualify if title indicates a person, committee, facility, or compound entry
    var nonLguKeywords = ['DR.', 'HON.', 'RN', 'MD', 'RND', 'MPH', 'LPT', 'MMPA', 'TEAM', 'HOSPITAL', 'MEDICAL CENTER', 'MEDICAL CITY', 'CLINIC', 'INFIRMARY', 'PRIMARY CARE', 'SOCIETY', 'POLYMEDIC', 'REHABILITATION', 'JAIL', 'PRISON', 'BHS', 'CHORALE', 'ENSEMBLE', 'BARANGAY', 'BNS', 'CONTENDERS:', 'OFFICIAL CONTENDERS', 'CONGRATULATIONS'];
    for (var i = 0; i < nonLguKeywords.length; i++) {
      if (title.indexOf(nonLguKeywords[i]) !== -1) return false;
    }

    // Must not have an extensive list of citations
    if (Array.isArray(s.citations) && s.citations.length > 0) return false;
    if (typeof s.subtitle === 'string' && s.subtitle.indexOf(' | ') !== -1) {
      var parts = s.subtitle.split(' | ');
      if (parts.length >= 2) return false;
    }

    return true;
  }

  window.resolveImageFallback = function (img) {
    if (!img) return;
    var step = parseInt(img.dataset.step || '0', 10);
    var rawSrc = img.getAttribute('src') || '';
    var filename = rawSrc.split('/').pop().split('\\').pop();
    var decoded = decodeURIComponent(filename);

    var isNestedDeck = (typeof window !== 'undefined' && window.location && typeof window.location.pathname === 'string' && (window.location.pathname.indexOf('/tb-summit-2026/') !== -1 || window.location.pathname.indexOf('/nutrition-congress-2026/') !== -1 || window.location.pathname.indexOf('/community-health-workers-2026/') !== -1));
    var p1 = isNestedDeck ? '../../' : '../';
    var p2 = isNestedDeck ? '../' : '../../';

    var fallbacks = [
      p1 + 'shared/assets/lgu-logos/' + decoded,
      p1 + 'images/LGU Logo/' + decoded,
      p1 + 'images/LGU Logo/New folder/' + decoded,
      p2 + 'shared/assets/lgu-logos/' + decoded,
      p2 + 'images/LGU Logo/' + decoded,
      p2 + 'images/LGU Logo/New folder/' + decoded,
      p1 + 'shared/assets/speakers/' + decoded,
      p1 + 'images/' + decoded,
      p2 + 'shared/assets/speakers/' + decoded,
      p2 + 'images/' + decoded,
      p1 + 'assets/photos/' + decoded,
      p1 + 'tb-summit-2026/assets/photos/' + decoded,
      p2 + 'tb-summit-2026/assets/photos/' + decoded,
      '../assets/photos/' + decoded
    ];

    if (step < fallbacks.length) {
      img.dataset.step = (step + 1).toString();
      img.src = fallbacks[step];
    } else {
      img.style.display = 'none';
      if (img.parentElement && img.parentElement.classList.contains('awardee-photo-frame')) {
        img.parentElement.style.display = 'none';
      }
    }
  };

  var activeSlideshowTimer = null;
  var activeCountdownTimer = null;

  function renderCurrentSlide() {
    if (activeSlideshowTimer) {
      clearInterval(activeSlideshowTimer);
      activeSlideshowTimer = null;
    }
    if (activeCountdownTimer) {
      clearInterval(activeCountdownTimer);
      activeCountdownTimer = null;
    }
    var viewport = document.getElementById('slideViewport');
    if (!viewport || !slides[currentIndex]) return;

    var s = slides[currentIndex];
    var html = '';
    var logosHtml = (s.hideLogos || s.type === 'scorecard') ? '' : getLogosHtml();

    if (s.type === 'title') {
      html = [
        '<div class="slide active">',
        '  <div class="award-card">',
        logosHtml,
        (s.subEvent === '' || s.hideSubEvent) ? '' : '    <div class="title-event-header">' + escapeHtml(s.subEvent || 'Province of Davao del Norte') + '</div>',
        '    <h1 class="title-main-heading"><span>' + escapeHtml(s.title) + '</span></h1>',
        '    <div class="title-category-badge">' + escapeHtml(s.category) + '</div>',
        '    <div class="ceremonial-divider">',
        '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
        '    </div>',
        s.citation ? '    <p class="title-citation">' + escapeHtml(s.citation) + '</p>' : '',
        '  </div>',
        '</div>'
      ].join('');
    } else if (s.type === 'closing') {
      html = [
        '<div class="slide active">',
        '  <div class="award-card">',
        logosHtml,
        '    <h1 class="closing-heading">' + escapeHtml(s.title) + '</h1>',
        '    <div class="closing-sub">' + escapeHtml(s.subtitle || 'CONGRATULATIONS') + '</div>',
        '    <div class="ceremonial-divider">',
        '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
        '    </div>',
        s.citation ? '    <p class="closing-citation">' + escapeHtml(s.citation) + '</p>' : '',
        '  </div>',
        '</div>'
      ].join('');
    } else if (s.type === 'section') {
      var categoriesHtml = '';
      if (s.categories && Array.isArray(s.categories)) {
        categoriesHtml = [
          '<div class="section-categories-row">',
          s.categories.map(function (c) {
            return '<div class="section-category-pill">' + escapeHtml(c) + '</div>';
          }).join(''),
          '</div>'
        ].join('');
      } else if (s.subtitle) {
        var cats = s.subtitle.indexOf(' | ') !== -1 ? s.subtitle.split(' | ') : s.subtitle.split(' · ');
        categoriesHtml = [
          '<div class="section-categories-row">',
          cats.map(function (c) {
            return '<div class="section-category-pill">' + escapeHtml(c.trim()) + '</div>';
          }).join(''),
          '</div>'
        ].join('');
      }

      html = [
        '<div class="slide active">',
        '  <div class="award-card section-card' + (s.noPanel ? ' award-card--no-panel' : '') + '">',
        logosHtml,
        s.categoryTag ? '<div class="section-badge">' + escapeHtml(s.categoryTag) + '</div>' : '',
        '    <h1 class="section-title"><span>' + escapeHtml(s.title) + '</span></h1>',
        '    <div class="ceremonial-divider">',
        '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
        '    </div>',
        categoriesHtml,
        '  </div>',
        '</div>'
      ].join('');
    } else if (s.type === 'logos-grid' || (Array.isArray(s.lgus) && s.lgus.length > 0)) {
      var lgusGridHtml = [
        '<div class="lgu-logos-grid lgu-logos-grid--' + (s.lgus ? s.lgus.length : 6) + '">',
        (s.lgus || []).map(function (lgu) {
          var lguImg = lgu.image || '';
          var lguName = lgu.name || lgu.title || '';
          return [
            '<div class="lgu-grid-item">',
            '  <div class="lgu-item-logo-frame">',
            '    <img src="' + escapeHtml(lguImg) + '" alt="' + escapeHtml(lguName) + '" class="lgu-item-logo-img" onerror="window.resolveImageFallback(this);" />',
            '  </div>',
            '  <div class="lgu-item-name">' + escapeHtml(lguName) + '</div>',
            '</div>'
          ].join('\n');
        }).join('\n'),
        '</div>'
      ].join('\n');

      var gridCitationsHtml = '';
      if (Array.isArray(s.citations) && s.citations.length > 0) {
        gridCitationsHtml = [
          '<div class="citations-grid" style="margin-top: clamp(0.5rem, 1vh, 1rem);">',
          s.citations.map(function (item) {
            return '<div class="citation-pill"><span class="pill-star">✦</span><span class="pill-text">' + escapeHtml(item) + '</span></div>';
          }).join(''),
          '</div>'
        ].join('');
      }

      var citationQuoteHtml = s.citation ? '<p class="title-citation" style="margin-top: clamp(0.5rem, 1vh, 1rem); max-width: 960px; margin-left: auto; margin-right: auto;">' + escapeHtml(s.citation) + '</p>' : '';

      html = [
        '<div class="slide active">',
        '  <div class="award-card lgu-grid-card">',
        logosHtml,
        s.categoryTag ? '<div class="section-badge">' + escapeHtml(s.categoryTag) + '</div>' : '',
        '    <h1 class="lgu-grid-title"><span>' + escapeHtml(s.title) + '</span></h1>',
        s.subtitle ? '    <div class="awardee-subtitle" style="margin-bottom: clamp(0.3rem, 0.7vh, 0.7rem);">' + escapeHtml(s.subtitle) + '</div>' : '',
        '    <div class="ceremonial-divider">',
        '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
        '    </div>',
        lgusGridHtml,
        gridCitationsHtml,
        citationQuoteHtml,
        '  </div>',
        '</div>'
      ].join('');
    } else if (s.type === 'image') {
      html = [
        '<div class="slide active">',
        '  <div class="award-card scorecard-card">',
        s.categoryTag ? '    <div class="awardee-category-tag">' + escapeHtml(s.categoryTag) + '</div>' : '',
        '    <h1 class="awardee-name" style="font-size:clamp(1.4rem, 2.4vw, 2.2rem);">' + escapeHtml(s.title) + '</h1>',
        s.subtitle ? '    <div class="awardee-subtitle">' + escapeHtml(s.subtitle) + '</div>' : '',
        '    <div class="ceremonial-divider">',
        '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
        '    </div>',
        '    <div class="scorecard-image-box">',
        '      <img src="' + escapeHtml(s.image || '') + '" alt="' + escapeHtml(s.title) + '" class="scorecard-full-img" />',
        '    </div>',
        '  </div>',
        '</div>'
      ].join('');
    } else if (s.type === 'podium_showcase') {
      var contendersHtml = (s.contenders || []).map(function (c) {
        var cardCls = 'podium-contender-card' +
                      (c.justEliminated ? ' podium-contender-card--eliminating' : (c.faded ? ' podium-contender-card--faded' : ''));
        return [
          '<div class="' + cardCls + '">',
          '  <div class="podium-contender-photo-wrap">',
          '    <img src="' + escapeHtml(c.image || '') + '" alt="' + escapeHtml(c.name || '') + '" class="podium-contender-img" />',
          c.rankLabel ? '    <span class="podium-contender-badge">' + escapeHtml(c.rankLabel) + '</span>' : '',
          '  </div>',
          c.name ? '  <div class="podium-contender-name">' + escapeHtml(c.name) + '</div>' : '',
          c.subtitle ? '  <div class="podium-contender-sub">' + escapeHtml(c.subtitle) + '</div>' : '',
          '</div>'
        ].join('');
      }).join('');

      var gridCls = 'podium-contenders-grid' + (s.shuffle ? ' podium-contenders-grid--shuffle' : '');
      var countdownHtml = s.countdown ? '<div id="podiumCountdown" class="podium-countdown">' + s.countdown + '</div>' : '';
      html = [
        '<div class="slide active">',
        '  <div class="award-card award-card--podium-showcase">',
        logosHtml,
        s.category ? '    <div class="awardee-category-tag">' + escapeHtml(s.category) + '</div>' : '',
        '    <h1 class="awardee-name">' + escapeHtml(s.title) + '</h1>',
        s.subtitle ? '    <div class="awardee-subtitle">' + escapeHtml(s.subtitle) + '</div>' : '',
        '    <div class="ceremonial-divider">',
        '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
        '    </div>',
        countdownHtml,
        '    <div class="' + gridCls + '">',
        contendersHtml,
        '    </div>',
        '  </div>',
        '</div>'
      ].join('');
    } else if (s.type === 'pledge') {
      var paragraphsHtml = (s.paragraphs || []).map(function (p) {
        var isSlogan = p.indexOf('ONE PROVINCE') !== -1 || p === 'TOGETHER, WE CAN.' || p === 'SO HELP US GOD.';
        var cls = 'pledge-paragraph' + (isSlogan ? ' pledge-paragraph--highlight' : '');
        return '<p class="' + cls + '">' + escapeHtml(p) + '</p>';
      }).join('');

      html = [
        '<div class="slide active">',
        '  <div class="award-card award-card--pledge">',
        logosHtml,
        s.category ? '    <div class="awardee-category-tag">' + escapeHtml(s.category) + '</div>' : '',
        '    <h1 class="awardee-name">' + escapeHtml(s.title) + '</h1>',
        s.subtitle ? '    <div class="awardee-subtitle">' + escapeHtml(s.subtitle) + '</div>' : '',
        '    <div class="ceremonial-divider">',
        '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
        '    </div>',
        '    <div id="pledgeScrollBox" class="pledge-scroll-box" tabindex="0">',
        paragraphsHtml,
        '    </div>',
        '  </div>',
        '</div>'
      ].join('');
    } else if (s.type === 'scorecard') {
      var bodyHtml = '';
      if (s.programs && s.totals) {
        var podiumHtml = [
          '<div class="scorecard-podium-row">',
          '  <div class="scorecard-podium-card rank-1">',
          '    <div class="podium-rank-badge">🥇 1st Place (Champion)</div>',
          '    <div class="podium-entity-name">TAGUM CITY</div>',
          '    <div class="podium-score">90.93%</div>',
          '    <div class="podium-pts">690 Total Points</div>',
          '  </div>',
          '  <div class="scorecard-podium-card rank-2">',
          '    <div class="podium-rank-badge">🥈 2nd Place</div>',
          '    <div class="podium-entity-name">PANABO CITY</div>',
          '    <div class="podium-score">88.03%</div>',
          '    <div class="podium-pts">680 Total Points</div>',
          '  </div>',
          '  <div class="scorecard-podium-card rank-3">',
          '    <div class="podium-rank-badge">🥉 3rd Place</div>',
          '    <div class="podium-entity-name">IGACOS</div>',
          '    <div class="podium-score">74.23%</div>',
          '    <div class="podium-pts">580 Total Points</div>',
          '  </div>',
          '</div>'
        ].join('');

        var rowsHtml = s.programs.map(function (p) {
          return [
            '<tr>',
            '  <td class="td-prog-name">' + escapeHtml(p.name) + '</td>',
            '  <td class="td-weight">' + escapeHtml(p.weight) + '</td>',
            '  <td class="td-col-rank-1">' + p.tagum.pts + '</td>',
            '  <td class="td-col-rank-1" style="font-weight:700; color:#B45309;">' + escapeHtml(p.tagum.avg) + '</td>',
            '  <td class="td-col-rank-2">' + p.panabo.pts + '</td>',
            '  <td class="td-col-rank-2" style="font-weight:700; color:#1E293B;">' + escapeHtml(p.panabo.avg) + '</td>',
            '  <td class="td-col-rank-3">' + p.igacos.pts + '</td>',
            '  <td class="td-col-rank-3" style="font-weight:700; color:#9A3412;">' + escapeHtml(p.igacos.avg) + '</td>',
            '</tr>'
          ].join('');
        }).join('');

        var tableHtml = [
          '<div class="scorecard-table-wrap">',
          '<table class="scorecard-table">',
          '  <thead>',
          '    <tr>',
          '      <th rowspan="2" style="width:34%;">HEALTH PROGRAMS</th>',
          '      <th rowspan="2" class="th-weight">WEIGHT</th>',
          '      <th colspan="2" class="th-rank-1">TAGUM CITY 🥇</th>',
          '      <th colspan="2" class="th-rank-2">PANABO CITY 🥈</th>',
          '      <th colspan="2" class="th-rank-3">IGACOS 🥉</th>',
          '    </tr>',
          '    <tr>',
          '      <th class="th-subhead">POINTS</th><th class="th-subhead">AVERAGE</th>',
          '      <th class="th-subhead">POINTS</th><th class="th-subhead">AVERAGE</th>',
          '      <th class="th-subhead">POINTS</th><th class="th-subhead">AVERAGE</th>',
          '    </tr>',
          '  </thead>',
          '  <tbody>',
          rowsHtml,
          '    <tr class="tr-total">',
          '      <td class="td-prog-name" style="font-weight:900;">FINAL TOTAL SCORE</td>',
          '      <td>100%</td>',
          '      <td colspan="2" class="td-total-cell td-col-rank-1 rank-1">',
          '        <div class="score-total-dual">',
          '          <span class="total-pts">690 pts</span>',
          '          <span class="total-score">90.93%</span>',
          '          <span class="total-rank">🥇 1st Place (Champion)</span>',
          '        </div>',
          '      </td>',
          '      <td colspan="2" class="td-total-cell td-col-rank-2 rank-2">',
          '        <div class="score-total-dual">',
          '          <span class="total-pts">680 pts</span>',
          '          <span class="total-score">88.03%</span>',
          '          <span class="total-rank">🥈 2nd Place</span>',
          '        </div>',
          '      </td>',
          '      <td colspan="2" class="td-total-cell td-col-rank-3 rank-3">',
          '        <div class="score-total-dual">',
          '          <span class="total-pts">580 pts</span>',
          '          <span class="total-score">74.23%</span>',
          '          <span class="total-rank">🥉 3rd Place</span>',
          '        </div>',
          '      </td>',
          '    </tr>',
          '  </tbody>',
          '</table>',
          '</div>'
        ].join('');

        bodyHtml = podiumHtml + tableHtml;
      } else if (s.municipalityPrograms && s.municipalityTotals) {
        var munPodiumHtml = [
          '<div class="scorecard-podium-row">',
          '  <div class="scorecard-podium-card rank-1">',
          '    <div class="podium-rank-badge">🥇 1st Place</div>',
          '    <div class="podium-entity-name">NEW CORELLA</div>',
          '    <div class="podium-score">82.40%</div>',
          '    <div class="podium-pts">630 Total Points</div>',
          '  </div>',
          '  <div class="scorecard-podium-card rank-2">',
          '    <div class="podium-rank-badge">🥈 2nd Place</div>',
          '    <div class="podium-entity-name">B.E. DUJALI</div>',
          '    <div class="podium-score">80.48%</div>',
          '    <div class="podium-pts">620 Total Points</div>',
          '  </div>',
          '  <div class="scorecard-podium-card rank-3">',
          '    <div class="podium-rank-badge">🥉 3rd Place</div>',
          '    <div class="podium-entity-name">STO. TOMAS</div>',
          '    <div class="podium-score">76.49%</div>',
          '    <div class="podium-pts">580 Total Points</div>',
          '  </div>',
          '</div>'
        ].join('');

        var munColumns = [
          { key: 'newCorella', name: 'NEW CORELLA', thClass: 'th-rank-1', colClass: 'td-col-rank-1', rankClass: 'rank-1', badge: '🥇 1st' },
          { key: 'sawata', name: 'SAWATA', thClass: '', colClass: '', rankClass: '', badge: '8th' },
          { key: 'kapalong', name: 'KAPALONG', thClass: '', colClass: '', rankClass: '', badge: '4th' },
          { key: 'asuncion', name: 'ASUNCION', thClass: '', colClass: '', rankClass: '', badge: '7th' },
          { key: 'talaingod', name: 'TALAINGOD', thClass: '', colClass: '', rankClass: '', badge: '6th' },
          { key: 'beDujali', name: 'B.E. DUJALI', thClass: 'th-rank-2', colClass: 'td-col-rank-2', rankClass: 'rank-2', badge: '🥈 2nd' },
          { key: 'carmen', name: 'CARMEN', thClass: '', colClass: '', rankClass: '', badge: '5th' },
          { key: 'stoTomas', name: 'STO. TOMAS', thClass: 'th-rank-3', colClass: 'td-col-rank-3', rankClass: 'rank-3', badge: '🥉 3rd' }
        ];

        var munTotalsMap = {};
        if (Array.isArray(s.municipalityTotals)) {
          s.municipalityTotals.forEach(function (m) {
            if (m && m.key) munTotalsMap[m.key] = m;
          });
        }

        function renderMunCell(cell, colClass, rankClass) {
          if (!cell) return '<td class="' + (colClass || '') + '">-</td>';
          if (typeof cell === 'object') {
            var ptsText = cell.pts != null ? cell.pts + ' pts' : '';
            var avgText = cell.avg != null ? escapeHtml(cell.avg) : '';
            return '<td class="td-mun-score ' + (colClass || '') + '">' +
              '<div class="score-dual-cell">' +
              (ptsText ? '<span class="cell-pts">' + ptsText + '</span>' : '') +
              '<span class="cell-avg' + (rankClass ? ' ' + rankClass : '') + '">' + avgText + '</span>' +
              '</div></td>';
          }
          return '<td class="td-mun-score ' + (colClass || '') + '">' +
            '<div class="score-dual-cell"><span class="cell-avg">' + escapeHtml(cell) + '</span></div></td>';
        }

        var munRows = s.municipalityPrograms.map(function (p) {
          var tds = [
            '  <td class="td-prog-name">' + escapeHtml(p.name) + '</td>',
            '  <td class="td-weight">' + escapeHtml(p.weight) + '</td>'
          ];
          munColumns.forEach(function (col) {
            var cellData = p.scores ? p.scores[col.key] : null;
            tds.push('  ' + renderMunCell(cellData, col.colClass, col.rankClass));
          });
          return '<tr>\n' + tds.join('\n') + '\n</tr>';
        }).join('');

        var totalCells = munColumns.map(function (col) {
          var tot = munTotalsMap[col.key];
          var pts = tot && tot.pts != null ? tot.pts + ' pts' : '';
          var score = tot && tot.score ? escapeHtml(tot.score) : '';
          var badge = tot && (tot.badge || tot.rank) ? escapeHtml(tot.badge || tot.rank) : col.badge;
          return [
            '  <td class="td-total-cell ' + col.colClass + ' ' + col.rankClass + '">',
            '    <div class="score-total-dual">',
            pts ? '      <span class="total-pts">' + pts + '</span>' : '',
            '      <span class="total-score">' + score + '</span>',
            '      <span class="total-rank">' + badge + '</span>',
            '    </div>',
            '  </td>'
          ].join('\n');
        }).join('\n');

        var munTable = [
          '<div class="scorecard-table-wrap">',
          '<table class="scorecard-table">',
          '  <thead>',
          '    <tr>',
          '      <th style="width:23%;">HEALTH PROGRAMS</th>',
          '      <th class="th-weight">WT</th>',
          munColumns.map(function (col) {
            var thBadge = col.rankClass === 'rank-1' ? ' 🥇' : (col.rankClass === 'rank-2' ? ' 🥈' : (col.rankClass === 'rank-3' ? ' 🥉' : ''));
            return '      <th class="' + col.thClass + '">' + escapeHtml(col.name) + thBadge + '</th>';
          }).join('\n'),
          '    </tr>',
          '  </thead>',
          '  <tbody>',
          munRows,
          '    <tr class="tr-total">',
          '      <td class="td-prog-name" style="font-weight:900;">FINAL TOTAL EVALUATION</td>',
          '      <td>100%</td>',
          totalCells,
          '    </tr>',
          '  </tbody>',
          '</table>',
          '</div>'
        ].join('\n');

        bodyHtml = munPodiumHtml + munTable;
      }

      html = [
        '<div class="slide active">',
        '  <div class="award-card scorecard-card">',
        s.categoryTag ? '    <div class="awardee-category-tag">' + escapeHtml(s.categoryTag) + '</div>' : '',
        '    <h1 class="awardee-name" style="font-size:clamp(1.3rem, 2.2vw, 2rem); margin-bottom:4px;">' + escapeHtml(s.title) + '</h1>',
        s.subtitle ? '    <div class="awardee-subtitle" style="margin-bottom:6px;">' + escapeHtml(s.subtitle) + '</div>' : '',
        bodyHtml,
        '  </div>',
        '</div>'
      ].join('');
    } else {
      var citationsList = [];
      var hasExplicitCitations = Array.isArray(s.citations) && s.citations.length > 0;
      if (hasExplicitCitations) {
        citationsList = s.citations;
      } else if (typeof s.subtitle === 'string' && s.subtitle.indexOf(' | ') !== -1) {
        citationsList = s.subtitle.split(' | ').map(function (c) { return c.trim(); }).filter(Boolean);
      }

      var logoInfo = findLguLogo(s.title);
      var isLguOnly = isOnlyLguSlide(s);
      var displayImage = s.image;

      var isNestedDeck = (typeof window !== 'undefined' && window.location && typeof window.location.pathname === 'string' && (window.location.pathname.indexOf('/tb-summit-2026/') !== -1 || window.location.pathname.indexOf('/nutrition-congress-2026/') !== -1 || window.location.pathname.indexOf('/community-health-workers-2026/') !== -1));
      var depthPrefix = isNestedDeck ? '../../' : '../';

      if (!displayImage && !s.video && !(s.slideshow && s.slideshow.length) && isLguOnly && logoInfo && !s.noLogo) {
        displayImage = depthPrefix + 'shared/assets/lgu-logos/' + logoInfo.png;
      }

      var isLogo = s.isLogo || (displayImage && (displayImage.indexOf('lgu-logos') !== -1 || displayImage.indexOf('LGU Logo') !== -1)) || (!s.image && isLguOnly && !s.video && !s.noLogo);

      var hasPills = hasExplicitCitations ? (citationsList.length > 0) : (citationsList.length >= 2);
      var isMany = citationsList.length >= 4;
      var hasSlideshow = s.slideshow && s.slideshow.length > 0;
      var hasLargeVideo = !hasSlideshow && s.video && !displayImage;
      var cardClass = 'award-card' + 
                      (displayImage ? (isLogo ? ' award-card--with-photo award-card--with-logo' : ' award-card--with-photo') : '') + 
                      (hasSlideshow ? ' award-card--slideshow' : '') +
                      (hasLargeVideo ? ' award-card--video' : '') +
                      (s.largeTitle ? ' award-card--hero-title' : '') +
                      (s.noPanel ? ' award-card--no-panel' : '') +
                      (s.highlightAward ? ' award-card--highlight-award' : '') +
                      (s.biggerName ? ' award-card--bigger-name' : '') +
                      (isMany ? ' award-card--multi-awards' : (hasPills ? ' award-card--few-awards' : ''));
      var gridClass = 'citations-grid ' + (isMany ? 'citations-grid--2col' : 'citations-grid--1col');
      var categoryTag = s.category
        ? (s.highlightAward
            ? '<div class="awardee-award-hero">' + escapeHtml(s.category) + '</div>'
            : '<div class="awardee-category-tag">' + escapeHtml(s.category) + '</div>')
        : '';

      var videoHtml = '';
      if (s.slideshow && s.slideshow.length > 0) {
        videoHtml = [
          '<div class="awardee-slideshow-frame">',
          '  <img id="awardeeSlideshowImg" src="' + escapeHtml(s.slideshow[0]) + '" alt="' + escapeHtml(s.title || 'Slideshow') + '" class="awardee-slideshow-img" />',
          '  <div id="awardeeSlideshowCounter" class="awardee-slideshow-counter">1 / ' + s.slideshow.length + '</div>',
          '</div>'
        ].join('');
      } else if (s.video) {
        videoHtml = [
          '<div class="awardee-video-frame">',
          '  <video src="' + escapeHtml(s.video) + '" class="awardee-video-player" controls autoplay loop muted playsinline></video>',
          '</div>'
        ].join('');
      }

      var photoHtml = '';
      if (displayImage) {
        var frameClass = isLogo ? 'awardee-photo-frame awardee-logo-frame' : 'awardee-photo-frame';
        var imgClass = isLogo ? 'awardee-photo-img awardee-logo-img' : 'awardee-photo-img';
        photoHtml = [
          '<div class="' + frameClass + '">',
          '  <img src="' + escapeHtml(displayImage) + '" alt="' + escapeHtml(s.title || (isLogo ? 'LGU Logo' : 'Speaker')) + '" class="' + imgClass + '" onerror="window.resolveImageFallback(this);" />',
          '</div>'
        ].join('');
      }

      var subHtml = '';
      if (s.subtitle) {
        var joinedCitations = citationsList.join(' | ');
        var isSubtitleCitations = (s.subtitle === joinedCitations) || 
                                  (!hasExplicitCitations && citationsList.length >= 2);
        if (!isSubtitleCitations) {
          var subMargin = hasPills ? 'margin-bottom: clamp(0.6rem, 1.2vh, 1.2rem);' : '';
          subHtml = '<div class="awardee-subtitle"' + (subMargin ? ' style="' + subMargin + '"' : '') + '>' + escapeHtml(s.subtitle) + '</div>';
        }
      }

      var deptHtml = s.department ? '<div class="awardee-department">' + escapeHtml(s.department) + '</div>' : '';

      var contentHtml = '';
      if (hasPills) {
        contentHtml = [
          '<div class="' + gridClass + '">',
          citationsList.map(function (item) {
            var lower = item.toLowerCase();
            var isHighlight = lower.indexOf('harmonized') !== -1 ||
                              lower.indexOf('highest donation rate') !== -1 ||
                              lower.indexOf('high donation rate') !== -1;
            var pillClass = 'citation-pill' + (isHighlight ? ' citation-pill--highlight' : '');
            return '<div class="' + pillClass + '">' +
                   '  <span class="pill-star">✦</span>' +
                   '  <span class="pill-text">' + escapeHtml(item) + '</span>' +
                   '</div>';
          }).join(''),
          '</div>'
        ].join('');
      }

      var citationHtml = s.citation ? '<p class="title-citation" style="margin-top: clamp(0.6rem, 1.2vh, 1.2rem);">' + escapeHtml(s.citation) + '</p>' : '';
      var repHtml = '';
      if (s.representedBy) {
        var repLines = String(s.representedBy).split('\n');
        if (repLines.length >= 2 && repLines[0].toLowerCase().indexOf('represented by') !== -1) {
          repHtml = '<div class="awardee-represented">' +
            '<span class="awardee-represented-label">' + escapeHtml(repLines[0]) + '</span>' +
            '<span class="awardee-represented-name">' + escapeHtml(repLines[1]) + '</span>' +
            (repLines.length > 2 ? '<span class="awardee-represented-role">' + escapeHtml(repLines.slice(2).join('\n')) + '</span>' : '') +
            '</div>';
        } else {
          repHtml = '<div class="awardee-represented">' + escapeHtml(s.representedBy) + '</div>';
        }
      }

      var nameCls = 'awardee-name' + (s.singleLine ? ' awardee-name--single-line' : '');
      var titleInnerHtml = escapeHtml(s.title);
      if (s.firstLineNoWrap && typeof s.title === 'string' && s.title.indexOf('\n') !== -1) {
        var tParts = s.title.split('\n');
        titleInnerHtml = '<span class="awardee-line-nowrap">' + escapeHtml(tParts[0]) + '</span>\n' + escapeHtml(tParts.slice(1).join('\n'));
      }
      var titleSubHtml = s.titleSub ? '<div class="awardee-title-sub">' + escapeHtml(s.titleSub) + '</div>' : '';

      var isSpeakerCard = displayImage && !isLogo && !s.photoAfterTitle;
      if (isSpeakerCard) {
        html = [
          '<div class="slide active">',
          '  <div class="' + cardClass + '">',
          logosHtml,
          categoryTag,
          photoHtml,
          videoHtml,
          '    <h1 class="' + nameCls + '">' + titleInnerHtml + '</h1>',
          titleSubHtml,
          '    <div class="ceremonial-divider">',
          '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
          '    </div>',
          subHtml,
          repHtml,
          deptHtml,
          contentHtml,
          citationHtml,
          '  </div>',
          '</div>'
        ].join('');
      } else {
        var useTwoCol = Boolean(s.photoAfterTitle && displayImage && !isLogo && (subHtml || repHtml || deptHtml || contentHtml || citationHtml));
        var twoColSubHtml = subHtml;
        if (useTwoCol && s.subtitle) {
          var subLines = String(s.subtitle).split(/\n|\s+·\s+/).map(function (t) { return t.trim(); }).filter(Boolean);
          if (subLines.length > 0) {
            twoColSubHtml = '<div class="awardee-two-col-details">' + subLines.map(function (line, idx) {
              var isScore = line.toLowerCase().indexOf('overall score') !== -1 || line.toLowerCase().indexOf('score:') !== -1;
              var cls = isScore
                ? 'awardee-two-col-score'
                : ('awardee-two-col-line' + (idx === 0 ? ' awardee-two-col-line--primary' : ''));
              return '<div class="' + cls + '">' + escapeHtml(line) + '</div>';
            }).join('') + '</div>';
          }
        }
        var bodyBlock = useTwoCol
          ? [
              '    <div class="awardee-two-col">',
              '      <div class="awardee-two-col-media">' + photoHtml + videoHtml + '</div>',
              '      <div class="awardee-two-col-info">' + twoColSubHtml + repHtml + deptHtml + contentHtml + citationHtml + '</div>',
              '    </div>'
            ].join('')
          : [photoHtml, videoHtml, subHtml, repHtml, deptHtml, contentHtml, citationHtml].join('');
        html = [
          '<div class="slide active">',
          '  <div class="' + cardClass + '">',
          logosHtml,
          categoryTag,
          '    <h1 class="' + nameCls + '">' + titleInnerHtml + '</h1>',
          titleSubHtml,
          '    <div class="ceremonial-divider">',
          '      <svg viewBox="0 0 24 24"><path d="M12 2L15.09 8.26L22 9.27L17 14.14L18.18 21.02L12 17.77L5.82 21.02L7 14.14L2 9.27L8.91 8.26L12 2Z"/></svg>',
          '    </div>',
          bodyBlock,
          '  </div>',
          '</div>'
        ].join('');
      }
    }

    viewport.innerHTML = html;

    // Auto-shrink single-line names so they fit cleanly inside the card's padded content box & between the curtains
    function fitSingleLineNames() {
      var singleLineEls = viewport.querySelectorAll('.awardee-name--single-line, .awardee-line-nowrap');
      for (var si = 0; si < singleLineEls.length; si++) {
        var el = singleLineEls[si];
        el.style.removeProperty('font-size');
        var cardEl = el.closest ? el.closest('.award-card') : el.parentElement;
        var csCard = cardEl ? window.getComputedStyle(cardEl) : null;
        var padH = csCard ? (parseFloat(csCard.paddingLeft || 0) + parseFloat(csCard.paddingRight || 0)) : 0;
        var cardInnerW = cardEl ? (cardEl.clientWidth - padH - 12) : (window.innerWidth * 0.64);
        var maxW = Math.max(200, Math.min(cardInnerW, window.innerWidth * 0.66));
        var fs = parseFloat(window.getComputedStyle(el).fontSize);
        while (el.scrollWidth > maxW && fs > 12) {
          fs -= 1;
          el.style.setProperty('font-size', fs + 'px', 'important');
        }
      }
    }
    fitSingleLineNames();
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(fitSingleLineNames);
    }

    if (s.autoConfetti) {
      triggerConfetti();
      if (s.autoConfetti === 'grand') {
        setTimeout(triggerConfetti, 550);
      }
    }

    if (s.countdown && s.countdown > 0) {
      (function (startVal, shouldAdvance) {
        var remaining = startVal;
        var el = document.getElementById('podiumCountdown');
        if (!el) return;
        activeCountdownTimer = setInterval(function () {
          remaining -= 1;
          if (!document.body.contains(el)) {
            clearInterval(activeCountdownTimer);
            activeCountdownTimer = null;
            return;
          }
          if (remaining > 0) {
            el.textContent = remaining;
            el.classList.remove('podium-countdown--beat');
            void el.offsetWidth;
            el.classList.add('podium-countdown--beat');
          } else {
            el.textContent = 'REVEAL!';
            el.classList.add('podium-countdown--done');
            clearInterval(activeCountdownTimer);
            activeCountdownTimer = null;
            if (shouldAdvance) {
              setTimeout(function () {
                goToSlide(currentIndex + 1);
              }, 350);
            }
          }
        }, 1000);
      })(s.countdown, !!s.autoAdvance);
    }

    if (s.slideshow && s.slideshow.length > 1) {
      (function (photos) {
        var idx = 0;
        var imgEl = document.getElementById('awardeeSlideshowImg');
        var counterEl = document.getElementById('awardeeSlideshowCounter');
        if (!imgEl) return;
        activeSlideshowTimer = setInterval(function () {
          idx = (idx + 1) % photos.length;
          imgEl.style.opacity = '0.15';
          setTimeout(function () {
            if (!document.body.contains(imgEl)) return;
            imgEl.src = photos[idx];
            if (counterEl) counterEl.textContent = (idx + 1) + ' / ' + photos.length;
            imgEl.style.opacity = '1';
          }, 220);
        }, 4000);
      })(s.slideshow);
    }
  }

  function updateControls() {
    var counter = document.getElementById('slideCounter');
    if (counter) {
      var cur = currentIndex + 1;
      var curStr = cur < 10 ? '0' + cur : '' + cur;
      var totalStr = slides.length < 10 ? '0' + slides.length : '' + slides.length;
      counter.textContent = curStr + ' / ' + totalStr;
    }

    var progressBar = document.getElementById('progressBar');
    if (progressBar && slides.length > 1) {
      var pct = (currentIndex / (slides.length - 1)) * 100;
      progressBar.style.width = pct + '%';
    }
  }

  function renderDrawerGrid(query) {
    var grid = document.getElementById('drawerGrid');
    if (!grid) return;

    var filter = (query || '').toLowerCase().trim();
    var filtered = slides.filter(function (s) {
      if (!filter) return true;
      var matchTitle = s.title && s.title.toLowerCase().indexOf(filter) !== -1;
      var matchSub = s.subtitle && s.subtitle.toLowerCase().indexOf(filter) !== -1;
      var matchCat = s.category && s.category.toLowerCase().indexOf(filter) !== -1;
      var matchCitations = s.citations && Array.isArray(s.citations) && s.citations.some(function (c) {
        return c.toLowerCase().indexOf(filter) !== -1;
      });
      var matchDept = s.department && s.department.toLowerCase().indexOf(filter) !== -1;
      var matchLgus = s.lgus && Array.isArray(s.lgus) && s.lgus.some(function (l) {
        return (l.name && l.name.toLowerCase().indexOf(filter) !== -1) || (l.title && l.title.toLowerCase().indexOf(filter) !== -1);
      });
      return matchTitle || matchSub || matchCat || matchCitations || matchDept || matchLgus;
    });

    if (filtered.length === 0) {
      grid.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 40px; color: var(--slate-subtext);">No awardees found matching "' + escapeHtml(filter) + '"</div>';
      return;
    }

    grid.innerHTML = filtered.map(function (s) {
      var numLabel = s.type === 'title' ? 'START' : (s.type === 'closing' ? 'FINALE' : (s.type === 'section' ? 'SECTION' : (s.type === 'logos-grid' ? 'TIER' : (s.categoryTag || 'AWARDEE'))));
      var subText = (Array.isArray(s.lgus) && s.lgus.length > 0 ? s.lgus.map(function(l){ return l.name || l.title; }).join(' · ') : '') ||
                    (s.categories && Array.isArray(s.categories) ? s.categories.join(' · ') : '') ||
                    (Array.isArray(s.citations) && s.citations.length > 0 && s.citations.length <= 4 ? s.citations.join(' · ') : '') ||
                    s.subtitle || s.category || '';
      var isActive = s.id === currentIndex ? ' active' : '';
      return [
        '<div class="drawer-card' + isActive + '" onclick="window.PresentationEngine.goToSlide(' + s.id + '); window.PresentationEngine.toggleDrawer(false);">',
        '  <div>',
        '    <div class="drawer-card-num">' + numLabel + '</div>',
        '    <div class="drawer-card-title">' + escapeHtml(s.title) + '</div>',
        '  </div>',
        '  <div class="drawer-card-sub">' + escapeHtml(subText) + '</div>',
        '</div>'
      ].join('');
    }).join('');
  }

  function escapeHtml(str) {
    if (!str) return '';
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function triggerConfetti() {
    for (var i = 0; i < 90; i++) {
      confettiParticles.push({
        x: window.innerWidth * (0.3 + Math.random() * 0.4),
        y: window.innerHeight * 0.7,
        vx: (Math.random() - 0.5) * 16,
        vy: -Math.random() * 14 - 6,
        size: Math.random() * 9 + 5,
        color: (function (c) { return c[Math.floor(Math.random() * c.length)]; })(window.THEME_CONFETTI || ['#D81B60', '#1E88E5', '#D4AF37', '#F48FB1', '#81D4FA', '#FFD54F']),
        rotation: Math.random() * 360,
        vr: (Math.random() - 0.5) * 12,
        alpha: 1,
        life: 0
      });
    }
  }

  function drawRealPetal(ctx, p) {
    var w = p.size;
    var h = p.size * p.aspect;

    ctx.save();
    ctx.translate(p.x, p.y);
    ctx.rotate(p.rotation);

    // 3D perspective flip and roll
    var flipScale = Math.cos(p.flipPhase);
    var rollScale = Math.cos(p.rollPhase) * 0.85 + 0.15;
    ctx.scale(rollScale, flipScale);

    // Realistic Sakura / Blossom Petal path with notched top
    ctx.beginPath();
    ctx.moveTo(0, h * 0.5); // base (tapered stem attachment)
    ctx.bezierCurveTo(-w * 0.55, h * 0.25, -w * 0.65, -h * 0.2, -w * 0.25, -h * 0.45);
    ctx.quadraticCurveTo(0, -h * 0.38, w * 0.25, -h * 0.45); // top center petal notch
    ctx.bezierCurveTo(w * 0.65, -h * 0.2, w * 0.55, h * 0.25, 0, h * 0.5);
    ctx.closePath();

    // Dual-tone organic petal gradient
    var grad = ctx.createLinearGradient(0, h * 0.5, 0, -h * 0.5);
    var themeStops = window.THEME_PETAL_STOPS && window.THEME_PETAL_STOPS[p.variant];
    if (themeStops) {
      // Theme override: [[offset, 'r, g, b', alphaScale], ...]
      themeStops.forEach(function (st) {
        grad.addColorStop(st[0], 'rgba(' + st[1] + ', ' + p.alpha * st[2] + ')');
      });
    } else if (p.variant === 0) {
      grad.addColorStop(0, 'rgba(233, 30, 99, ' + p.alpha * 0.75 + ')');   // deep rose base
      grad.addColorStop(0.5, 'rgba(244, 143, 177, ' + p.alpha * 0.7 + ')'); // sakura pink
      grad.addColorStop(1, 'rgba(255, 235, 240, ' + p.alpha * 0.65 + ')');  // soft tip
    } else if (p.variant === 1) {
      grad.addColorStop(0, 'rgba(240, 98, 146, ' + p.alpha * 0.8 + ')');
      grad.addColorStop(0.6, 'rgba(248, 187, 208, ' + p.alpha * 0.7 + ')');
      grad.addColorStop(1, 'rgba(255, 255, 255, ' + p.alpha * 0.75 + ')');
    } else {
      // Subtle sky-blue touched lilac blossom for theme harmony
      grad.addColorStop(0, 'rgba(244, 143, 177, ' + p.alpha * 0.75 + ')');
      grad.addColorStop(0.5, 'rgba(225, 190, 231, ' + p.alpha * 0.65 + ')');
      grad.addColorStop(1, 'rgba(179, 229, 252, ' + p.alpha * 0.6 + ')');
    }
    ctx.fillStyle = grad;
    ctx.fill();

    // Subtle translucent petal spine / central vein
    ctx.beginPath();
    ctx.moveTo(0, h * 0.44);
    ctx.quadraticCurveTo(w * 0.04, 0, 0, -h * 0.28);
    ctx.strokeStyle = 'rgba(255, 255, 255, ' + p.alpha * 0.45 + ')';
    ctx.lineWidth = 1;
    ctx.stroke();

    ctx.restore();
  }

  function setupCanvas() {
    var canvas = document.getElementById('petalsCanvas');
    if (!canvas || !canvas.getContext) return;

    var ctx = canvas.getContext('2d');
    function resize() {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    }
    window.addEventListener('resize', resize);
    resize();

    function createPetal(w, h, randomY) {
      return {
        x: Math.random() * w,
        y: randomY ? Math.random() * h : -30,
        size: Math.random() * 12 + 14,       // 14px to 26px
        aspect: Math.random() * 0.35 + 1.25, // 1.25 to 1.6
        speedY: Math.random() * 0.55 + 0.65, // base fall speed
        driftX: Math.random() * 0.4 - 0.2,   // slow ambient wind
        swayPhase: Math.random() * Math.PI * 2,
        swaySpeed: Math.random() * 0.02 + 0.015,
        swayAmp: Math.random() * 1.4 + 0.8,
        flipPhase: Math.random() * Math.PI * 2,
        flipSpeed: Math.random() * 0.03 + 0.02,
        rollPhase: Math.random() * Math.PI * 2,
        rollSpeed: Math.random() * 0.02 + 0.015,
        rotation: Math.random() * Math.PI * 2,
        rotationSpeed: (Math.random() - 0.5) * 0.018,
        alpha: Math.random() * 0.35 + 0.65,
        variant: Math.floor(Math.random() * 3)
      };
    }

    // Gala glitter mode (window.PARTICLE_STYLE = 'glitter'): falling gold & silver dust, flakes and sparks
    var glitterMode = window.PARTICLE_STYLE === 'glitter';
    var GLITTER_GOLD = ['255, 215, 120', '212, 175, 55', '247, 231, 161', '255, 196, 64'];
    var GLITTER_SILVER = ['242, 243, 245', '200, 204, 212', '255, 255, 255'];

    function createGlitter(w, h, randomY) {
      var r = Math.random();
      var kind = r < 0.62 ? 'dust' : (r < 0.94 ? 'flake' : 'spark');
      var palette = Math.random() < 0.68 ? GLITTER_GOLD : GLITTER_SILVER;
      return {
        kind: kind,
        x: Math.random() * w,
        y: randomY ? Math.random() * h : -10 - Math.random() * 40,
        size: kind === 'dust' ? Math.random() * 1.4 + 0.6 : (kind === 'flake' ? Math.random() * 2.4 + 1.6 : Math.random() * 7 + 6),
        speedY: kind === 'dust' ? Math.random() * 0.5 + 0.25 : (kind === 'flake' ? Math.random() * 0.9 + 0.6 : Math.random() * 0.45 + 0.3),
        driftX: Math.random() * 0.3 - 0.15,
        swayPhase: Math.random() * Math.PI * 2,
        swaySpeed: Math.random() * 0.02 + 0.008,
        swayAmp: Math.random() * 0.5 + 0.15,
        twinkle: Math.random() * Math.PI * 2,
        twinkleSpeed: Math.random() * 0.08 + 0.03,
        rotation: Math.random() * Math.PI * 2,
        rotationSpeed: (Math.random() - 0.5) * 0.12,
        color: palette[Math.floor(Math.random() * palette.length)],
        alpha: Math.random() * 0.4 + 0.6
      };
    }

    // Pre-rendered glitter sprites: every glow/gradient is drawn ONCE here, then each frame only copies pixels (drawImage).
    var spriteCache = {};
    function makeSprite(kind, color) {
      var key = kind + '|' + color;
      if (spriteCache[key]) return spriteCache[key];
      var size = kind === 'spark' ? 64 : 16;
      var c = document.createElement('canvas');
      c.width = c.height = size;
      var x = c.getContext('2d');
      var m = size / 2;
      if (kind === 'dust') {
        var gd = x.createRadialGradient(m, m, 0, m, m, m);
        gd.addColorStop(0, 'rgba(255, 255, 255, 1)');
        gd.addColorStop(0.3, 'rgba(' + color + ', 0.95)');
        gd.addColorStop(1, 'rgba(' + color + ', 0)');
        x.fillStyle = gd;
        x.fillRect(0, 0, size, size);
      } else if (kind === 'flake') {
        x.shadowColor = 'rgba(' + color + ', 0.9)';
        x.shadowBlur = 4;
        x.fillStyle = 'rgb(' + color + ')';
        x.fillRect(4, 5, 8, 6);
      } else {
        var gs = x.createRadialGradient(m, m, 0, m, m, m);
        gs.addColorStop(0, 'rgba(255, 255, 255, 0.95)');
        gs.addColorStop(0.18, 'rgba(' + color + ', 0.55)');
        gs.addColorStop(1, 'rgba(' + color + ', 0)');
        x.fillStyle = gs;
        x.fillRect(0, 0, size, size);
        var len = m * 0.95;
        x.fillStyle = 'rgba(255, 250, 230, 0.95)';
        x.beginPath();
        x.moveTo(m, m - len); x.quadraticCurveTo(m, m, m + len, m);
        x.quadraticCurveTo(m, m, m, m + len); x.quadraticCurveTo(m, m, m - len, m);
        x.quadraticCurveTo(m, m, m, m - len);
        x.fill();
      }
      spriteCache[key] = c;
      return c;
    }

    function drawGlitter(ctx, g) {
      var tw = 0.5 + 0.5 * Math.sin(g.twinkle); // 0..1 shimmer
      var sprite = g.sprite || (g.sprite = makeSprite(g.kind, g.color));
      if (g.kind === 'dust') {
        var d = g.size * 3;
        ctx.globalAlpha = g.alpha * (0.35 + 0.65 * tw);
        ctx.drawImage(sprite, g.x - d / 2, g.y - d / 2, d, d);
      } else if (g.kind === 'flake') {
        // Tumbling foil: height follows the flip so the flake flashes as it catches light
        var flash = Math.abs(Math.cos(g.rotation));
        var w = g.size * 2, h = g.size * 2 * (0.2 + 0.8 * flash);
        ctx.globalAlpha = g.alpha * (0.3 + 0.7 * flash);
        ctx.drawImage(sprite, g.x - w / 2, g.y - h / 2, w, h);
      } else {
        var len = g.size * 2.2 * (0.55 + 0.75 * tw);
        ctx.globalAlpha = g.alpha * (0.4 + 0.6 * tw);
        ctx.drawImage(sprite, g.x - len / 2, g.y - len / 2, len, len);
      }
    }

    // Budget: ~1 piece per 11,000 px² (≈150 on 1080p), fewer with reduced-motion; auto-trims on slow machines.
    function glitterBudget() {
      var n = Math.round((canvas.width * canvas.height) / 11000);
      if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) n = Math.round(n * 0.35);
      return Math.max(50, Math.min(170, n));
    }
    var frameTimes = [];
    var lastFrameTs = 0;
    function trackPerformance(ts) {
      if (lastFrameTs) frameTimes.push(ts - lastFrameTs);
      lastFrameTs = ts;
      if (frameTimes.length >= 90) {
        var avg = frameTimes.reduce(function (a, b) { return a + b; }, 0) / frameTimes.length;
        frameTimes = [];
        if (avg > 26 && particles.length > 50) {
          particles.length = Math.max(50, Math.round(particles.length * 0.7));
        }
      }
    }
    document.addEventListener('visibilitychange', function () { lastFrameTs = 0; frameTimes = []; });

    particles = [];
    if (glitterMode) {
      var glitterCount = glitterBudget();
      for (var gi = 0; gi < glitterCount; gi++) {
        particles.push(createGlitter(canvas.width, canvas.height, true));
      }
    } else {
      // Create 32 realistic fluttering petals
      for (var i = 0; i < 32; i++) {
        particles.push(createPetal(canvas.width, canvas.height, true));
      }
    }

    function animate(ts) {
      ctx.clearRect(0, 0, canvas.width, canvas.height);

      if (isPetalsActive && glitterMode) {
        trackPerformance(ts || 0);
        ctx.globalCompositeOperation = 'lighter';
        particles.forEach(function (g) {
          g.swayPhase += g.swaySpeed;
          g.twinkle += g.twinkleSpeed;
          g.rotation += g.rotationSpeed;
          g.y += g.speedY;
          g.x += Math.sin(g.swayPhase) * g.swayAmp + g.driftX;
          if (g.y > canvas.height + 12) {
            g.sprite = null;
            Object.assign(g, createGlitter(canvas.width, canvas.height, false));
          }
          if (g.x > canvas.width + 12) g.x = -12;
          if (g.x < -12) g.x = canvas.width + 12;
          drawGlitter(ctx, g);
        });
        ctx.globalAlpha = 1;
        ctx.globalCompositeOperation = 'source-over';
      } else if (isPetalsActive) {
        particles.forEach(function (p) {
          p.swayPhase += p.swaySpeed;
          p.flipPhase += p.flipSpeed;
          p.rollPhase += p.rollSpeed;
          p.rotation += p.rotationSpeed;

          // Aerodynamic lift: petal floats slower when flat, glides down faster when edge-on
          var flatFactor = Math.abs(Math.cos(p.flipPhase));
          var currentSpeedY = p.speedY * (0.6 + 0.6 * (1 - flatFactor));
          p.y += currentSpeedY;

          // Lateral pendulum oscillation + ambient wind drift
          p.x += Math.sin(p.swayPhase) * p.swayAmp + p.driftX;

          if (p.y > canvas.height + 30) {
            Object.assign(p, createPetal(canvas.width, canvas.height, false));
          }
          if (p.x > canvas.width + 30) p.x = -30;
          if (p.x < -30) p.x = canvas.width + 30;

          drawRealPetal(ctx, p);
        });
      }

      // Animate celebratory confetti
      for (var j = confettiParticles.length - 1; j >= 0; j--) {
        var cp = confettiParticles[j];
        cp.x += cp.vx;
        cp.y += cp.vy;
        cp.vy += 0.35; // gravity
        cp.rotation += cp.vr;
        cp.life++;

        if (cp.life > 140) {
          cp.alpha -= 0.03;
        }

        if (cp.alpha <= 0 || cp.y > canvas.height + 30) {
          confettiParticles.splice(j, 1);
          continue;
        }

        ctx.save();
        ctx.globalAlpha = Math.max(0, cp.alpha);
        ctx.translate(cp.x, cp.y);
        ctx.rotate((cp.rotation * Math.PI) / 180);
        ctx.fillStyle = cp.color;
        ctx.fillRect(-cp.size / 2, -cp.size / 2, cp.size, cp.size * 0.7);
        ctx.restore();
      }

      requestAnimationFrame(animate);
    }
    requestAnimationFrame(animate);
  }

  function setupEventListeners() {
    document.addEventListener('keydown', function (e) {
      var searchInput = document.getElementById('drawerSearch');
      if (document.activeElement === searchInput) {
        if (e.key === 'Escape') {
          toggleDrawer(false);
        }
        return;
      }

      switch (e.key) {
        case 'ArrowRight':
        case 'ArrowDown':
        case ' ':
        case 'Enter':
        case 'PageDown':
          e.preventDefault();
          next();
          break;
        case 'ArrowLeft':
        case 'ArrowUp':
        case 'PageUp':
        case 'Backspace':
          e.preventDefault();
          prev();
          break;
        case 'Home':
          e.preventDefault();
          goToSlide(0);
          break;
        case 'End':
          e.preventDefault();
          goToSlide(slides.length - 1);
          break;
        case 'f':
        case 'F':
          e.preventDefault();
          toggleFullscreen();
          break;
        case 'p':
        case 'P':
          e.preventDefault();
          openPresenterView();
          break;
        case 'g':
        case 'G':
        case 'Escape':
          e.preventDefault();
          toggleDrawer();
          break;
        case 'c':
        case 'C':
          e.preventDefault();
          triggerConfetti();
          break;
        case 'm':
        case 'M':
          e.preventDefault();
          toggleSound();
          break;
        case 'h':
        case 'H':
          e.preventDefault();
          toggleControls();
          break;
        case 'b':
        case 'B':
          e.preventDefault();
          togglePanelBorder();
          break;
      }
    });

    if (typeof window !== 'undefined') {
      window.addEventListener('message', function (e) {
        if (e.data && e.data.type === 'RENDER_SLIDE' && typeof e.data.slideIndex === 'number') {
          goToSlide(e.data.slideIndex);
        }
      });

      window.addEventListener('hashchange', function () {
        goToSlide(getInitialSlideIndex());
      });
    }

    var controlBar = document.getElementById('controlBar');
    if (controlBar) {
      controlBar.addEventListener('mouseenter', function () {
        isHoveringControls = true;
        clearTimeout(controlsTimeout);
      });
      controlBar.addEventListener('mouseleave', function () {
        isHoveringControls = false;
        resetControlsTimeout();
      });
    }

    document.addEventListener('mousemove', function () {
      resetControlsTimeout();
    });

    document.addEventListener('click', function () {
      if (isControlsLockedHidden) {
        toggleControls(true);
      } else {
        resetControlsTimeout();
      }
    });

    if (typeof window !== 'undefined') {
      window.addEventListener('message', function (e) {
        if (e.data && e.data.type === 'RENDER_SLIDE' && typeof e.data.slideIndex === 'number') {
          goToSlide(e.data.slideIndex);
        }
      });

      window.addEventListener('hashchange', function () {
        goToSlide(getInitialSlideIndex());
      });
    }

    var touchStartX = 0;
    var touchStartY = 0;
    document.addEventListener('touchstart', function (e) {
      if (e.touches && e.touches[0]) {
        touchStartX = e.touches[0].clientX;
        touchStartY = e.touches[0].clientY;
      }
    }, { passive: true });

    document.addEventListener('touchend', function (e) {
      if (isDrawerOpen) return;
      if (e.changedTouches && e.changedTouches[0]) {
        var diffX = e.changedTouches[0].clientX - touchStartX;
        var diffY = e.changedTouches[0].clientY - touchStartY;
        if (Math.abs(diffX) > 50 && Math.abs(diffX) > Math.abs(diffY)) {
          if (diffX < 0) next();
          else prev();
        }
      }
    }, { passive: true });

    var searchInput = document.getElementById('drawerSearch');
    if (searchInput) {
      searchInput.addEventListener('input', function (e) {
        renderDrawerGrid(e.target.value);
      });
    }
  }

  function getInitialSlideIndex() {
    try {
      if (window.location && window.location.hash) {
        var hash = window.location.hash.replace('#', '').trim();
        if (hash === 'last') {
          return Math.max(0, slides.length - 1);
        }
        var num = parseInt(hash, 10);
        if (!isNaN(num) && num >= 0 && num < slides.length) {
          return num;
        }
      }
    } catch (e) {}
    return 0;
  }

  function setupLiveSync() {
    var key = getDeckKey();
    if (typeof window !== 'undefined') {
      if (window.BroadcastChannel) {
        try {
          var bc = new BroadcastChannel('davnor_deck_sync');
          bc.onmessage = function (e) {
            if (e.data && (e.data.deckKey === key || e.data.deckKey === 'all')) {
              slides = loadSlides();
              renderCurrentSlide();
              updateControls();
              if (isDrawerOpen) renderDrawerGrid();
            }
          };
        } catch (e) {}

        if (!isIframe) {
          try {
            projectorBc = new BroadcastChannel('davnor_projector_sync');
            projectorBc.onmessage = function (e) {
              if (!e.data) return;
              if (e.data.action === 'NAVIGATE_DECK' && e.data.targetUrl) {
                window.location.href = e.data.targetUrl;
                return;
              }
              if (e.data.deckKey !== key) return;
              var action = e.data.action;
              if (action === 'GOTO_SLIDE' && typeof e.data.slideIndex === 'number') {
                isHandlingRemoteSync = true;
                goToSlide(e.data.slideIndex);
                isHandlingRemoteSync = false;
              } else if (action === 'NEXT_SLIDE') {
                isHandlingRemoteSync = true;
                next();
                isHandlingRemoteSync = false;
              } else if (action === 'PREV_SLIDE') {
                isHandlingRemoteSync = true;
                prev();
                isHandlingRemoteSync = false;
              } else if (action === 'TRIGGER_CONFETTI') {
                triggerConfetti();
              } else if (action === 'TRIGGER_SOUND') {
                playChime();
              } else if (action === 'SYNC_REQUEST') {
                try {
                  projectorBc.postMessage({
                    action: 'SYNC_RESPONSE',
                    slideIndex: currentIndex,
                    deckKey: key,
                    timestamp: Date.now()
                  });
                } catch (err) {}
              }
            };
          } catch (e) {}
        }
      }

      window.addEventListener('storage', function (e) {
        if (e.key === 'davnor_projector_sync_msg' && e.newValue) {
          try {
            var payload = JSON.parse(e.newValue);
            if (payload && payload.action === 'NAVIGATE_DECK' && payload.targetUrl) {
              window.location.href = payload.targetUrl;
              return;
            }
          } catch (err) {}
        }
        if (e.key === 'davnor_deck_' + key) {
          slides = loadSlides();
          renderCurrentSlide();
          updateControls();
          if (isDrawerOpen) renderDrawerGrid();
        }
      });

      // Supabase Cloud Live Sync
      if (window.CloudSync) {
        // 1. Initial fetch from Supabase Cloud
        window.CloudSync.fetchDeck(key, function (err, cloudSlides) {
          if (cloudSlides && Array.isArray(cloudSlides) && cloudSlides.length > 0) {
            if (JSON.stringify(cloudSlides) !== JSON.stringify(slides)) {
              slides = cloudSlides;
              renderCurrentSlide();
              updateControls();
              if (isDrawerOpen) renderDrawerGrid();
            }
          }
        });

        // 2. Background polling: check every 8 seconds for live updates from admin on another computer
        setInterval(function () {
          window.CloudSync.fetchDeck(key, function (err, latestSlides) {
            if (latestSlides && Array.isArray(latestSlides) && latestSlides.length > 0) {
              if (JSON.stringify(latestSlides) !== JSON.stringify(slides)) {
                slides = latestSlides;
                renderCurrentSlide();
                updateControls();
                if (isDrawerOpen) renderDrawerGrid();
              }
            }
          });
        }, 8000);
      }
    }
  }

  function init() {
    setupCanvas();
    setupEventListeners();
    setupLiveSync();
    goToSlide(getInitialSlideIndex());
    updateSoundBtn();
    injectHideButton();
    resetControlsTimeout();

    if (isProjectorMode) {
      isControlsLockedHidden = true;
      if (document.documentElement && document.documentElement.classList) {
        document.documentElement.classList.add('mode-projector');
      }
      var cBar = document.getElementById('controlBar');
      if (cBar) cBar.style.display = 'none';
      if (document.querySelector) {
        var pBar = document.querySelector('.progress-bar-container');
        if (pBar) pBar.style.display = 'none';
      }
      if (projectorBc) {
        try {
          projectorBc.postMessage({
            action: 'SYNC_REQUEST',
            deckKey: getDeckKey(),
            timestamp: Date.now()
          });
        } catch (e) {}
      }
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }

  function togglePanelBorder() {
    if (!document.body) return;
    var isNoPanel = document.body.classList.toggle('no-panel');
    try {
      localStorage.setItem('tb_no_panel', isNoPanel ? 'true' : 'false');
    } catch (e) {}
  }

  (function initPanelBorder() {
    if (!document.body) return;
    if (getDeckKey() === 'tb-00-program-flow') {
      document.body.classList.add('deck-center');
    }
    var saved = null;
    try { saved = localStorage.getItem('tb_no_panel'); } catch (e) {}
    var useNoPanel = saved !== null ? (saved === 'true') : !!window.DEFAULT_NO_PANEL;
    if (useNoPanel) {
      document.body.classList.add('no-panel');
    } else {
      document.body.classList.remove('no-panel');
    }
  })();

  window.PresentationEngine = {
    isProjectorMode: isProjectorMode,
    getCurrentIndex: getCurrentIndex,
    goToSlide: goToSlide,
    next: next,
    prev: prev,
    toggleFullscreen: toggleFullscreen,
    openPresenterView: openPresenterView,
    openPresenter: openPresenterView,
    toggleDrawer: toggleDrawer,
    toggleSound: toggleSound,
    triggerConfetti: triggerConfetti,
    toggleControls: toggleControls,
    togglePanelBorder: togglePanelBorder,
    reloadSlides: function () {
      slides = loadSlides();
      renderCurrentSlide();
      updateControls();
      if (isDrawerOpen) renderDrawerGrid();
    },
    getSlides: function () {
      return slides;
    },
    getDeckKey: getDeckKey
  };
})();
