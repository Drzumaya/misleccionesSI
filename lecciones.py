<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="theme-color" content="#0F2942" />
  <meta name="mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-title" content="SABI" />
  <title>Enseñanzas Bíblicas para la Salud Integral</title>

  <link rel="manifest" href="./manifest.json" />
  <link rel="icon" type="image/png" sizes="64x64" href="./favicon.png" />
  <link rel="icon" type="image/png" sizes="192x192" href="./icon-192.png" />
  <link rel="apple-touch-icon" sizes="512x512" href="./icon-512.png" />

  <style>
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: linear-gradient(160deg, #0F2942 0%, #173F63 100%);
      color: #FFFFFF;
      font-family: system-ui, -apple-system, sans-serif;
      padding: 20px;
      text-align: center;
    }
    .card {
      background: rgba(255, 255, 255, 0.07);
      border: 1.5px solid rgba(196, 154, 69, 0.65);
      border-radius: 18px;
      padding: 32px 24px;
      max-width: 440px;
      width: 100%;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.35);
    }
    .logo {
      width: 104px;
      height: 104px;
      border-radius: 22px;
      border: 2px solid #C49A45;
      margin-bottom: 16px;
    }
    h1 {
      font-size: 21px;
      margin: 0 0 8px 0;
      line-height: 1.3;
    }
    p.sub {
      font-size: 14px;
      color: #E2E8F0;
      margin: 0 0 24px 0;
      line-height: 1.5;
    }
    .btn {
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      width: 100%;
      padding: 13px 18px;
      margin-bottom: 12px;
      border-radius: 10px;
      font-size: 15px;
      font-weight: 700;
      text-decoration: none;
      cursor: pointer;
      border: none;
    }
    .btn-primary {
      background: #C49A45;
      color: #0F2942;
    }
    .btn-install {
      display: none;
      background: #FFFFFF;
      color: #0F2942;
    }
    .btn-apk {
      background: transparent;
      color: #FFFFFF;
      border: 1.5px solid rgba(255, 255, 255, 0.45);
      font-size: 14px;
    }
    .autor {
      margin-top: 18px;
      font-size: 12.5px;
      color: #CBD5E1;
    }
  </style>
</head>
<body>
  <div class="card">
    <img src="./icon-192.png" alt="Logo Salud Integral" class="logo" />
    <h1>Enseñanzas Bíblicas para la Salud Integral</h1>
    <p class="sub">Ocho dimensiones para la restauración del ser, diagnóstico interactivo y certificado de bautismo timbrado.</p>

    <a id="btn-abrir" href="#" class="btn btn-primary">
      📘 Entrar a las Lecciones
    </a>

    <button id="btn-instalar" type="button" class="btn btn-install">
      📲 Instalar App en este dispositivo
    </button>

    <a id="btn-apk" href="#" class="btn btn-apk">
      ⬇️ Descargar SaBi.apk (Android)
    </a>

    <div class="autor">Prof. Jacob Zumaya Prianti · Enfoque filosófico y teológico</div>
  </div>

  <script>
    if ("serviceWorker" in navigator) {
      window.addEventListener("load", () => {
        navigator.serviceWorker.register("./sw.js");
      });
    }

    async function iniciarApp() {
      let cfg = {};
      try {
        const resp = await fetch("./config.json", { cache: "no-store" });
        cfg = await resp.json();
      } catch (e) {
        console.error("No se pudo leer config.json", e);
      }

      const btnAbrir = document.getElementById("btn-abrir");
      const btnApk = document.getElementById("btn-apk");

      if (cfg.streamlit_url) {
        btnAbrir.href = cfg.streamlit_url;
      }
      if (cfg.apk_url) {
        btnApk.href = cfg.apk_url;
      }

      const esStandalone =
        window.matchMedia("(display-mode: standalone)").matches ||
        window.navigator.standalone === true;

      if (esStandalone && cfg.streamlit_url) {
        window.location.replace(cfg.streamlit_url);
      }
    }

    iniciarApp();

    let eventoInstalacion = null;
    const btnInstalar = document.getElementById("btn-instalar");

    window.addEventListener("beforeinstallprompt", (e) => {
      e.preventDefault();
      eventoInstalacion = e;
      btnInstalar.style.display = "flex";
    });

    btnInstalar.addEventListener("click", async () => {
      if (!eventoInstalacion) return;
      eventoInstalacion.prompt();
      const { outcome } = await eventoInstalacion.userChoice;
      if (outcome === "accepted") btnInstalar.style.display = "none";
      eventoInstalacion = null;
    });
  </script>
</body>
</html>
