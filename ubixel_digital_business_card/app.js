const params = new URLSearchParams(window.location.search);
const cardId = params.get("card");

const byId = (id) => document.getElementById(id);
const safeText = (id, value) => { byId(id).textContent = value || ""; };

function normalizePhone(phone) {
  return (phone || "").replace(/[^\d+]/g, "");
}
function createVCard(p) {
  const lines = [
    "BEGIN:VCARD", "VERSION:3.0",
    `FN:${p.name || ""}`,
    `ORG:${p.company || "UBIXEL"}`,
    `TITLE:${p.title_fr || ""}`,
    p.phone ? `TEL;TYPE=CELL:${p.phone}` : "",
    p.email ? `EMAIL:${p.email}` : "",
    p.website ? `URL:${p.website}` : "",
    p.location ? `ADR;TYPE=WORK:;;${p.location};;;;` : "",
    "END:VCARD"
  ].filter(Boolean);
  return lines.join("\r\n");
}
function downloadVCard(p) {
  const blob = new Blob([createVCard(p)], { type: "text/vcard;charset=utf-8" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url; a.download = `${(p.name || "contact").replace(/\s+/g, "-")}.vcf`;
  document.body.appendChild(a); a.click(); a.remove();
  URL.revokeObjectURL(url);
}
function renderSocials(socials = {}) {
  const labels = [
    ["linkedin", "in"], ["tiktok", "♪"], ["facebook", "f"],
    ["instagram", "◎"], ["x", "𝕏"]
  ];
  const container = byId("socials");
  labels.forEach(([key, label]) => {
    const url = socials[key];
    if (!url || url.includes("VOTRE-")) return;
    const a = document.createElement("a");
    a.href = url; a.target = "_blank"; a.rel = "noopener";
    a.textContent = label; a.setAttribute("aria-label", key);
    container.appendChild(a);
  });
}
async function init() {
  if (!cardId) {
    safeText("person-name", "Carte UBIXEL");
    safeText("title-fr", "Identifiant de carte manquant");
    return;
  }
  try {
    const response = await fetch(`data/${encodeURIComponent(cardId)}.json`);
    if (!response.ok) throw new Error("Fiche introuvable");
    const p = await response.json();

    document.title = `${p.name} | UBIXEL`;
    safeText("person-name", p.name);
    safeText("title-fr", p.title_fr);
    safeText("title-en", p.title_en);
    safeText("location", p.location);
    if (p.logo) byId("logo").src = p.logo;

    const phone = normalizePhone(p.phone);
    const whatsapp = (p.whatsapp || "").replace(/\D/g, "");
    byId("call-link").href = phone ? `tel:${phone}` : "#";
    byId("sms-link").href = phone ? `sms:${phone}` : "#";
    byId("whatsapp-link").href = whatsapp ? `https://wa.me/${whatsapp}` : "#";
    byId("email-link").href = p.email ? `mailto:${p.email}` : "#";
    byId("website-link").href = p.website || "https://www.ubixel.com";
    byId("save-contact").addEventListener("click", () => downloadVCard(p));
    renderSocials(p.socials);
  } catch (error) {
    safeText("person-name", "Carte introuvable");
    safeText("title-fr", "Vérifiez le QR code ou contactez UBIXEL.");
    console.error(error);
  }
}
byId("phone-toggle").addEventListener("click", () => {
  byId("phone-options").classList.toggle("hidden");
});
byId("year").textContent = new Date().getFullYear();
init();
