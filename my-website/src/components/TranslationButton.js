import React, { useState } from 'react';
import styles from './TranslationButton.module.css';

const TranslationButton = ({ content, targetLanguage = 'ur', onTranslate, apiEndpoint = '/api/v1/translate' }) => {
  const [isTranslating, setIsTranslating] = useState(false);
  const [translatedContent, setTranslatedContent] = useState(null);

  const handleTranslate = async () => {
    if (!content) return;

    setIsTranslating(true);

    try {
      const response = await callTranslationAPI(content, targetLanguage);

      setTranslatedContent(response.translatedContent);
      setIsTranslating(false);

      // Optionally call the parent callback
      if (onTranslate) {
        onTranslate(response.translatedContent);
      }
    } catch (error) {
      console.error('Translation error:', error);
      setIsTranslating(false);
    }
  };

  const callTranslationAPI = async (text, lang) => {
    try {
      // Use relative path or configurable endpoint to avoid CORS issues
      const response = await fetch(apiEndpoint, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          content: text,
          target_language: lang,
          source_language: 'en'
        })
      });

      if (!response.ok) {
        throw new Error(`Translation API error: ${response.status} - ${response.statusText}`);
      }

      const data = await response.json();
      return {
        translatedContent: data.translated_content || data.translatedContent,
        sourceLanguage: data.source_language || data.sourceLanguage,
        targetLanguage: data.target_language || data.targetLanguage,
        cacheUsed: data.cache_used || data.cacheUsed
      };
    } catch (error) {
      console.error('Translation API error:', error);
      // Fallback to original content if API fails
      return {
        translatedContent: `Translation failed: ${text.substring(0, 100)}... Check if translation API is available.`,
        sourceLanguage: 'en',
        targetLanguage: lang,
        cacheUsed: false
      };
    }
  };

  return (
    <div className={styles.translationContainer}>
      <button
        className={styles.translationButton}
        onClick={handleTranslate}
        disabled={isTranslating}
      >
        {isTranslating ? 'Translating...' : `Translate to ${targetLanguage.toUpperCase()}`}
      </button>

      {isTranslating && (
        <div className={styles.loadingIndicator}>
          <div className={styles.spinner}></div>
        </div>
      )}

      {translatedContent && (
        <div className={styles.translatedContent}>
          <h4>Translation:</h4>
          <p>{translatedContent}</p>
        </div>
      )}
    </div>
  );
};

export default TranslationButton;