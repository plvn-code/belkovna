/**
 * Store facts — from Instagram @belkovna_kz («BЭLKOVNA», 418K followers).
 * Bio: «Одежда, в которой ты заходишь — и тебя запоминают🎯 · Дизайнерский пошив из Казахстана🇰🇿 XS/XL · Алматы —
 * Ауэзова, 129 · KASPI QR», link wa.me/77772447636. Captions: showroom ул. Ауэзова, 129, 10:00–20:00 ежедневно без
 * выходных; «пишите в Direct, поможем подобрать модель и размер»; онлайн и офлайн; Kaspi 0-0-24 (5–8 ноября);
 * ликвидация осенне-зимней коллекции (ноябрь); personal exhibitions in Астана / Актау / Атырау.
 */
export type Chat = "whatsapp" | "telegram" | "direct" | "viber";

export const site = {
  name: "BЭLKOVNA",
  full: "BЭLKOVNA",
  /** typographic wordmark (header, footer, about); set `logo` to a CSS-mask PNG in /public/brand to use a traced logo */
  logoText: "BЭLKOVNA",
  logo: "" as string,
  /** first = default language (no URL prefix) */
  langs: ["ru"] as const,
  country: "KZ" as "KZ" | "UA",
  currency: "₸",
  phone: "+7 777 244 76 36",
  phoneHref: "tel:+77772447636",
  phone2: "" as string,
  /** the channel orders and questions go to */
  chat: "whatsapp" as Chat,
  whatsapp: "77772447636",
  telegram: "" as string,
  instagram: "belkovna_kz",
  city: { ru: "Алматы" },
  address: { ru: "Алматы, ул. Ауэзова, 129" } as { ru: string; kz?: string },
  hours: { ru: "Ежедневно 10:00–20:00, без выходных" } as { ru: string; kz?: string },
  mapUrl: "" as string,
  /** sizes UI: «Подберите мне» always; «По моим меркам» only for brands that sew to measure */
  measure: false,
  /** offer «Подберите мне» in the size picker (clothes); false for gadgets — no sizes → no picker */
  sizeHelp: true,
  /** what a «size» is for this store (Размер / Объём памяти / …) and the filter facet (Ткань / Серия / Материал) */
  sizeWord: { ru: "Размер" } as { ru: string; kz?: string },
  facetWord: { ru: "Ткань" } as { ru: string; kz?: string },
  /** «вещь/вещи/вещей» (clothes) or «товар/товара/товаров» */
  unit: "thing" as "thing" | "item",
  showSizeGuide: false,
  url: process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3068",
};

export const instagramUrl = `https://www.instagram.com/${site.instagram}/`;
export const directUrl = `https://ig.me/m/${site.instagram}`;
export const whatsappUrl = site.whatsapp ? `https://wa.me/${site.whatsapp}` : "";
export const telegramUrl = site.telegram ? `https://t.me/${site.telegram}` : "";
export const viberUrl = site.phoneHref ? `viber://chat?number=${encodeURIComponent(site.phoneHref.replace("tel:", ""))}` : "";

/** the main chat link; WhatsApp can carry a prefilled text, the others open the chat (the text is copied first) */
export const chatUrl = site.chat === "whatsapp" ? whatsappUrl : site.chat === "telegram" ? telegramUrl : site.chat === "viber" ? viberUrl : directUrl;
export const chatName = site.chat === "whatsapp" ? "WhatsApp" : site.chat === "telegram" ? "Telegram" : site.chat === "viber" ? "Viber" : "Direct";
export const chatPrefill = site.chat === "whatsapp";
export const chatLink = (text: string) => (chatPrefill ? `${whatsappUrl}?text=${encodeURIComponent(text)}` : chatUrl);
