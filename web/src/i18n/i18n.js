import en from "./locales/en.json";
import hi from "./locales/hi.json";
import pa from "./locales/pa.json";

export const translations = {
  en,
  hi,
  pa,
};

export const supportedLanguages = [
  {
    code: "en",
    name: "English",
    nativeName: "English",
  },
  {
    code: "hi",
    name: "Hindi",
    nativeName: "हिंदी",
  },
  {
    code: "pa",
    name: "Punjabi",
    nativeName: "ਪੰਜਾਬੀ",
  },
];

export function getTranslation(language, key) {
  const keys = key.split(".");

  let value = translations[language];

  for (const item of keys) {
    value = value?.[item];
  }

  return value ?? key;
}