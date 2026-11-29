import { visible } from "./shares.js";
import { SECURITY } from "./util.js";

const LANGS = { en: "" };
const WORDS = {
  en: { brand: "Flow Wisper", min: (n) => `${n} min`, made: "Bilingual meeting notes by Flow Wisper." },
};
const LANG_NAMES = { zh: "Chinese", en: "English", ja: "Japanese", ko: "Korean", es: "Spanish", fr: "French", de: "German", ru: "Russian", pt: "Portuguese", it: "Italian", ar: "Arabic", hi: "Hindi", th: "Thai", vi: "Vietnamese", id: "Indonesian" };

export function pickLang(request) {
  return "en";
}

const CSP = "default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'";

export async function page(request, env, id) {
  const lang = pickLang(request);
  const shell = await env.ASSETS.fetch(new URL(`/${LANGS[lang]}share/`, request.url));
  const v = await visible(env, id);
  const status = v.row ? 200 : v.status;
  const headers = new Headers({ "Content-Type": "text/html; charset=utf-8", "Cache-Control": "private, no-store", "Content-Security-Policy": CSP, ...SECURITY });
  let out = new HTMLRewriter();
  const url = new URL(request.url).origin + "/s/" + id;
  out = out.on('meta[property="og:url"]', { element: (e) => e.setAttribute("content", url) });
  if (v.row && v.row.mode === "open") {
    const w = WORDS[lang];
    const title = `${v.row.title} · ${w.brand}`;
    const langs = (v.row.langs || "").split(",").filter(Boolean).map((c) => LANG_NAMES[c] || c).join(" → ");
    const desc = v.row.og_desc || [w.min(Math.max(1, Math.round(v.row.duration / 60))), langs, w.made].filter(Boolean).join(" · ");
    out = out
      .on("title", { element: (e) => e.setInnerContent(title) })
      .on('meta[property="og:title"]', { element: (e) => e.setAttribute("content", title) })
      .on('meta[name="twitter:title"]', { element: (e) => e.setAttribute("content", title) })
      .on('meta[property="og:description"]', { element: (e) => e.setAttribute("content", desc) })
      .on('meta[name="twitter:description"]', { element: (e) => e.setAttribute("content", desc) })
      .on('meta[name="description"]', { element: (e) => e.setAttribute("content", desc) });
  }
  return out.transform(new Response(shell.body, { status, headers }));
}
