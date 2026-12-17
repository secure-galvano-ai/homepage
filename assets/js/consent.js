/*
 * Consent-Gate fuer Microsoft Clarity (Opt-in, DSGVO/TKG).
 * Clarity wird ausschliesslich nach aktiver Zustimmung geladen.
 * Entscheidung in localStorage; Widerruf ueber window.resetCookieConsent().
 */
(function () {
    'use strict';

    var STORAGE_KEY = 'cookie-consent';      // 'accepted' | 'rejected'
    var CLARITY_PROJECT_ID = 'wql3vpgrxl';

    function getConsent() {
        try { return localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
    }

    function setConsent(value) {
        try { localStorage.setItem(STORAGE_KEY, value); } catch (e) {}
    }

    // --- Microsoft Clarity laden + Sales-Funnel-Events auf den CTAs setzen ---
    var funnelVerdrahtet = false;

    // Auf localhost NICHT laden (02.09.2026). Jede lokale Vorschau, die im Banner
    // "Akzeptieren" klickt, landete sonst im Produktiv-Projekt: in der Historie stehen
    // deshalb 127.0.0.1:8123 und :8140 unter den beliebtesten Seiten. Das verfaelscht
    // Sitzungszahlen und fuellt Heatmaps und Aufzeichnungen mit Entwickler-Sitzungen.
    // Der Messlauf sah bisher vor, sie hinterher herauszurechnen -- das ist fehleranfaellig
    // und geht bei Heatmaps gar nicht. Die Funnel-Verdrahtung laeuft trotzdem, damit ein
    // kaputter Marker lokal auffaellt (window.clarity fehlt dann einfach).
    function istLokal() {
        var h = location.hostname;
        return h === 'localhost' || h === '127.0.0.1' || h === '::1' ||
               h === '' || /\.local$/.test(h);
    }

    // Eigene Besuche nicht messen (14.11.2026). Im Oktober/November stellte Edge 60 % der
    // Sitzungen, mobil kam kaum noch jemand, 38 von 78 Verweisen waren interne Seitenwechsel --
    // Verdacht: Stefans eigene Aufrufe und Pruefungen nach Aenderungen. Clarity kennt keinen
    // IP-Filter, also wird der Ausschluss im Browser gemerkt: einmal ?intern=1 aufrufen, dann
    // laedt dieser Browser Clarity nie wieder; ?intern=0 hebt es auf. Wie bei localhost laeuft
    // die Funnel-Verdrahtung weiter (window.clarity fehlt dann einfach).
    var INTERN_KEY = 'sgai-intern';

    function istIntern() {
        try {
            var m = /[?&]intern=([01])\b/.exec(location.search);
            if (m) {
                if (m[1] === '1') localStorage.setItem(INTERN_KEY, '1');
                else localStorage.removeItem(INTERN_KEY);
            }
            return localStorage.getItem(INTERN_KEY) === '1';
        } catch (e) { return false; }
    }

    function loadClarity() {
        if (!window.clarity && !istLokal() && !istIntern()) {
            (function (c, l, a, r, i, t, y) {
                c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
                t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
                y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
            })(window, document, 'clarity', 'script', CLARITY_PROJECT_ID);
        }
        // Ausserhalb des window.clarity-Checks: nach "Cookie-Einstellungen -> erneut
        // akzeptieren" ist clarity schon geladen, die Listener waeren sonst nie gesetzt.
        if (!funnelVerdrahtet) {
            funnelVerdrahtet = true;
            wireFunnelEvents();
        }
    }

    // CTA-Klicks als Clarity-Events -- ausschliesslich ueber data-funnel.
    //
    // Frueher liefen hier zusaetzlich drei generische Selektoren
    // (a[href*="outlook.office.com/book"] -> 'cta-erstgespraech', wa.me -> 'cta-whatsapp',
    // mailto: -> 'cta-email'). Weil jeder CTA ohnehin ein data-funnel traegt, feuerte
    // JEDER Klick zwei Events. In der Auswertung sah ein einzelner Buchungsklick dadurch
    // aus wie zwei -- die Zahlen liessen sich weder summieren noch vergleichen.
    // Entfernt am 10.08.2026. Voraussetzung dafuer: alle Buchungs-, Mail- und
    // WhatsApp-Links tragen ein data-funnel. Beim Anlegen neuer CTAs mit pruefen:
    //     grep -o '<a [^>]*\(outlook.office.com/book\|mailto:\|wa.me/\)[^>]*>' *.html | grep -v data-funnel
    function wireFunnelEvents() {
        document.querySelectorAll('[data-funnel]').forEach(function (el) {
            el.addEventListener('click', function () {
                if (window.clarity) window.clarity('event', el.getAttribute('data-funnel'));
            });
        });

        wireZiele();
        wirePdfDownloads();
        wireVideoInteraktion();
        wireEigeneVideos();
        wireScrollDepth();
        // Erklaervideos in den Angebotskarten melden sich selbst (assets/js/erklaervideo.js):
        // Klick-Start 'video-<data-video>', stumme Vorschau 'video-vorschau'. Ein play-Listener
        // hier wuerde die Vorschau als Start zaehlen.
    }

    // Feste Zielmarken: EIN Ereignis je Ziel, abgeleitet aus dem Linkziel statt aus dem
    // Knopf (seit 21.10.2026). Die cta-*-Namen haengen an Position und Seitenbau und
    // wechseln bei jedem Umbau -- 'ziel-termin' zaehlt dagegen jeden Buchungsklick, egal
    // wo der Knopf steht und ob er ein data-funnel traegt. Damit bleiben Monate vor und
    // nach einem Umbau vergleichbar.
    // Eigene Reihe, nie mit cta-* summieren: ein Klick feuert absichtlich beide (die Lehre
    // vom 10.08.2026 oben betraf zwei Namen in DERSELBEN Reihe).
    function zielVon(href) {
        if (!href) return null;
        if (href.indexOf('outlook.office.com/book') !== -1 || /\/termin\/?$/.test(href)) return 'termin';
        if (href.indexOf('mailto:') === 0) return 'mail';
        if (href.indexOf('wa.me/') !== -1) return 'whatsapp';
        if (/\.pdf$/.test(href)) return 'unterlage';
        return null;
    }

    function wireZiele() {
        document.querySelectorAll('a[href]').forEach(function (el) {
            var ziel = zielVon(el.getAttribute('href'));
            if (!ziel) return;
            el.addEventListener('click', function () {
                if (window.clarity) window.clarity('event', 'ziel-' + ziel);
            });
        });
    }

    // PDF-Downloads: eigenes Event je Dokument. Die Unternehmenspraesentation ist das
    // staerkste Sales-Asset und war bisher als einziges ungetrackt.
    // Traegt der Link bereits ein data-funnel, ist er oben schon verdrahtet -- sonst
    // entstuenden zwei verschiedene Event-Namen fuer denselben Klick (z. B.
    // 'pdf-musterbefund' aus dem Attribut und 'pdf-standortanalyse-musterbefund' aus
    // dem Dateinamen), die in der Auswertung wie zwei Downloads aussehen.
    function wirePdfDownloads() {
        document.querySelectorAll('a[href$=".pdf"]:not([data-funnel])').forEach(function (el) {
            var name = el.getAttribute('href').split('/').pop().replace(/\.pdf$/, '');
            el.addEventListener('click', function () {
                if (window.clarity) window.clarity('event', 'pdf-' + name);
            });
        });
    }

    // Video-Start ist ueber die YouTube-IFrame-API nur mit einem zusaetzlichen
    // Google-Skript messbar -- das wollen wir dem nocookie-Embed nicht antun.
    // Ersatz ohne Fremd-Request: Klickt jemand in das iframe, verliert das
    // Eltern-Dokument den Fokus und activeElement wird das iframe.
    //
    // Das Ereignis traegt seit 02.09.2026 den Namen des Videos aus data-video
    // (-> 'video-pitch', 'video-anwendung'). Vorher hiess es auf JEDER Seite
    // 'video-gestartet' -- damit liessen sich Startseiten-Pitch und Demo-Video in der
    // Auswertung nicht auseinanderhalten, und genau das ist die Frage, fuer die das
    // Demo-Video gedreht wurde. Ohne Attribut bleibt es beim alten Namen, damit eine
    // neue Einbindung nicht stillschweigend ungemessen bleibt.
    // ACHTUNG beim Vergleich mit aelteren Monaten: die Reihe 'video-gestartet' endet
    // am 02.09.2026, die beiden neuen beginnen dort.
    function wireVideoInteraktion() {
        var video = document.querySelector('iframe[src*="youtube"]');
        if (!video) return;
        var name = video.getAttribute('data-video');
        var ereignis = name ? 'video-' + name : 'video-gestartet';
        var gemeldet = false;
        window.addEventListener('blur', function () {
            if (gemeldet) return;
            if (document.activeElement === video) {
                gemeldet = true;
                if (window.clarity) window.clarity('event', ereignis);
            }
        });
    }

    // Selbst gehostete Videos mit nativen Controls (seit 17.12.2026; Live-Demo auf
    // agentic-ai.html): 'video-<data-video>' beim ersten Abspielen und
    // 'video-<data-video>-ende' beim Ende, je einmal je Seitenaufruf. Bis dahin war der
    // Start der Live-Demo ungemessen -- das iframe-Verfahren oben greift nur bei YouTube.
    // Die Erklaervideos (.ev) melden sich selbst (erklaervideo.js), sonst zaehlte die
    // stumme Vorschau als Start.
    function wireEigeneVideos() {
        document.querySelectorAll('video[data-video]').forEach(function (video) {
            if (video.closest('.ev')) return;
            var name = 'video-' + video.getAttribute('data-video');
            var gestartet = false, beendet = false;
            video.addEventListener('play', function () {
                if (gestartet) return;
                gestartet = true;
                if (window.clarity) window.clarity('event', name);
            });
            video.addEventListener('ended', function () {
                if (beendet) return;
                beendet = true;
                if (window.clarity) window.clarity('event', name + '-ende');
            });
        });
    }

    // Scroll-Tiefe als Clarity-Events (25/50/75/100 %), einmal pro Marke
    function wireScrollDepth() {
        var marks = [25, 50, 75, 100], hit = {};
        window.addEventListener('scroll', function () {
            var doc = document.documentElement;
            var scrollable = doc.scrollHeight - window.innerHeight;
            if (scrollable <= 0) return;
            var pct = (doc.scrollTop / scrollable) * 100;
            marks.forEach(function (m) {
                if (!hit[m] && pct >= m) {
                    hit[m] = true;
                    if (window.clarity) window.clarity('event', 'scroll-' + m);
                }
            });
        }, { passive: true });
    }

    // --- Consent-Banner ---
    function injectStyles() {
        var css = [
            '.consent-banner{position:fixed;left:16px;bottom:16px;z-index:95;max-width:440px;',
            'background:rgba(27,42,74,0.97);color:rgba(255,255,255,0.92);padding:16px 18px;',
            'border-radius:10px;box-shadow:0 8px 24px rgba(0,0,0,0.25);',
            "font-family:'Open Sans',Arial,sans-serif;font-size:0.82rem;line-height:1.55;}",
            '.consent-banner p{margin:0 0 12px;}',
            '.consent-banner a{color:#9CC4FF;text-decoration:underline;}',
            '.consent-actions{display:flex;gap:10px;}',
            '.consent-btn{flex:1;border:0;border-radius:6px;padding:8px 14px;',
            'font-family:inherit;font-weight:600;font-size:0.8rem;cursor:pointer;transition:opacity 0.2s;}',
            '.consent-btn:hover{opacity:0.85;}',
            '.consent-accept{background:#3D8C3E;color:#fff;}',
            '.consent-reject{background:rgba(255,255,255,0.15);color:#fff;}',
            // Mobil bewusst kompakt (31.08.2026): Auf 390x844 lag das Banner genau ueber
            // dem Hero-CTA bei y=705 -- wer es nicht wegklickt, sieht den Hauptknopf nie.
            // Nur Groesse, KEINE Textkuerzung: der Einwilligungstext bleibt wortgleich.
            // 03.09.2026, zweite Runde: Der Platzhalter `right:76px` fuer den WhatsApp-Knopf
            // zwang den Einwilligungstext in eine Zeile mehr -- das Banner begann dadurch bei
            // y 698 statt der am selben Tag gemessenen 714, und auf ausbildung.html lag der
            // HAUPT-Knopf (endet 702) darunter. Jetzt nimmt das Banner mobil die volle Breite
            // und der WhatsApp-Knopf tritt so lange zurueck; er steht ohnehin genau in der
            // Bannerzone und kommt nach der Antwort sofort wieder. Vier Pixel Abstand waren
            // keine Loesung, sondern ein Zufall. Nachher gemessen auf 390x844: Banner wieder
            // ab 714 (Hoehe 122 statt 138), Luft unter dem Hauptknopf +12 px auf
            // ausbildung.html und +45 px auf der Startseite.
            // ACHTUNG beim Nachmessen: Der Browser haelt diese Datei im Cache. Ohne
            // fetch('assets/js/consent.js',{cache:'reload'}) misst man die alte Fassung und
            // haelt eine wirksame Aenderung fuer wirkungslos -- genau das ist hier passiert.
            '@media(max-width:680px){.consent-banner{left:8px;right:8px;bottom:8px;max-width:none;',
            'padding:10px 12px;font-size:0.72rem;line-height:1.4;border-radius:8px;}',
            '.consent-banner p{margin:0 0 8px;}',
            '.consent-actions{gap:8px;}',
            '.consent-btn{padding:7px 10px;font-size:0.72rem;}',
            'html.consent-offen .wa-fab{display:none;}}',
            // Desktop grundsaetzlich rechts ueber dem WhatsApp-Knopf (03.09.2026, war zuvor
            // auf `max-height:860px` begrenzt). Die Hero-Knoepfe stehen links -- solange das
            // Banner ebenfalls links unten klebt, treffen sich die beiden, sobald der Hero
            // hoch genug ist. Das ist zweimal passiert: 1366x768 auf der Startseite (02.09.)
            // und 1280x900 ebenfalls dort (gemessen 03.09.) -- letzteres lag ausserhalb der
            // Hoehenschranke und blieb deshalb offen. Die Schranke abzuschaffen loest die
            // ganze Klasse statt des naechsten Einzelfalls.
            // Der WhatsApp-Knopf endet bei bottom 24px + 52px Hoehe, deshalb bottom:92px.
            // MOBIL (<=680px) bleibt es beim Balken unten: dort ist seitlich kein Platz. Die
            // Zweit-CTAs von index.html und ausbildung.html liegen dann in der Bannerzone --
            // bewusst hingenommen, die HAUPT-Knoepfe sind auf beiden Seiten frei (gemessen
            // 03.09.2026: Banner ab y 714, Hauptknopf endet 701 bzw. 702), und das Banner
            // verschwindet nach der ersten Antwort.
            '@media(min-width:681px){.consent-banner{left:auto;right:24px;',
            'bottom:92px;max-width:400px;}}'
        ].join('');
        var style = document.createElement('style');
        style.textContent = css;
        document.head.appendChild(style);
    }

    function showBanner() {
        injectStyles();
        var banner = document.createElement('div');
        banner.className = 'consent-banner';
        banner.setAttribute('role', 'region');
        // Englische Seiten liegen unter en/ (seit 12.10.2026): eigener Text, und der
        // Verweis muss eine Ebene hoeher zeigen -- die Datenschutzerklaerung gibt es nur
        // deutsch. Inhaltlich derselbe Einwilligungstext.
        var en = document.documentElement.lang === 'en';
        banner.setAttribute('aria-label', en ? 'Cookie consent' : 'Cookie-Zustimmung');
        banner.innerHTML = (en
            ? '<p>We use <strong>Microsoft Clarity</strong> to analyze anonymously how the site ' +
              'is used (heatmaps, clicks, session recordings). This helps us improve the site. ' +
              'Details: <a href="../datenschutz.html">privacy policy</a> (in German).</p>'
            : '<p>Wir nutzen <strong>Microsoft Clarity</strong> zur anonymen Analyse der Nutzung ' +
              '(Heatmaps, Klick-Verhalten, Sitzungsaufzeichnungen). Das hilft uns, die Seite zu ' +
              'verbessern. Details: <a href="datenschutz.html">Datenschutz</a>.</p>') +
            '<div class="consent-actions">' +
            '<button type="button" class="consent-btn consent-accept">' + (en ? 'Accept' : 'Akzeptieren') + '</button>' +
            '<button type="button" class="consent-btn consent-reject">' + (en ? 'Decline' : 'Ablehnen') + '</button>' +
            '</div>';
        document.body.appendChild(banner);
        // Solange das Banner steht, tritt der WhatsApp-Knopf mobil zurueck (siehe CSS oben).
        document.documentElement.classList.add('consent-offen');

        function schliessen() {
            banner.remove();
            document.documentElement.classList.remove('consent-offen');
        }

        banner.querySelector('.consent-accept').addEventListener('click', function () {
            setConsent('accepted');
            schliessen();
            loadClarity();
        });
        banner.querySelector('.consent-reject').addEventListener('click', function () {
            setConsent('rejected');
            schliessen();
        });
    }

    // --- Widerruf: Entscheidung loeschen, Banner erneut zeigen ---
    window.resetCookieConsent = function () {
        try { localStorage.removeItem(STORAGE_KEY); } catch (e) {}
        showBanner();
    };

    // --- Init ---
    function init() {
        istIntern();   // ?intern=1/0 sofort merken, auch wenn noch keine Zustimmung vorliegt
        document.querySelectorAll('.cookie-settings').forEach(function (el) {
            el.addEventListener('click', function (e) {
                e.preventDefault();
                window.resetCookieConsent();
            });
        });

        var consent = getConsent();
        if (consent === 'accepted') {
            loadClarity();
        } else if (consent !== 'rejected') {
            showBanner();
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }
})();
