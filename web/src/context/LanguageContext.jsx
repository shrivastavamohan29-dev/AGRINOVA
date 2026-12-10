import {
  createContext,
  useContext,
  useEffect,
  useState,
} from "react";

import {
  getTranslation,
  supportedLanguages,
} from "../i18n/i18n";

const LanguageContext = createContext(null);

export function LanguageProvider({ children }) {
  const [language, setLanguage] = useState(() => {
    return localStorage.getItem("agri_language") || "en";
  });

  useEffect(() => {
    localStorage.setItem(
      "agri_language",
      language
    );

    document.documentElement.lang = language;
  }, [language]);

  function changeLanguage(newLanguage) {
    const exists = supportedLanguages.some(
      (item) => item.code === newLanguage
    );

    if (!exists) {
      return;
    }

    setLanguage(newLanguage);
  }

  function t(key) {
    return getTranslation(
      language,
      key
    );
  }

  const value = {
    language,
    changeLanguage,
    supportedLanguages,
    t,
  };

  return (
    <LanguageContext.Provider value={value}>
      {children}
    </LanguageContext.Provider>
  );
}

export function useLanguage() {
  const context = useContext(LanguageContext);

  if (!context) {
    throw new Error(
      "useLanguage must be used inside LanguageProvider"
    );
  }

  return context;
}