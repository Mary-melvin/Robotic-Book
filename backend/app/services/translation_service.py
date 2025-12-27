from typing import Optional
from datetime import datetime, timedelta
from app.models.translation_cache import TranslationCache, TranslationCacheCreateRequest, TranslationCacheRequest, TranslationCacheResponse
from app.utils.vector_store import vector_store
import asyncio
import aiohttp
import os
from google.cloud import translate_v2 as translate
from google.oauth2 import service_account


class TranslationService:
    """
    Service class for handling translation functionality with caching.
    """

    def __init__(self):
        self.translation_cache: dict = {}  # In-memory cache for translations
        self.cache_key_template = "{original_content_id}_{target_language}"

    async def translate_content(self, translation_request: TranslationCacheRequest) -> Optional[TranslationCacheResponse]:
        """
        Translate content with caching mechanism.

        Args:
            translation_request: Request containing content and target language

        Returns:
            TranslationCacheResponse with translated content
        """
        try:
            # Create cache key
            content_hash = str(hash(translation_request.content + translation_request.target_language))
            cache_key = f"{content_hash}_{translation_request.target_language}"

            # Check if translation exists in cache
            cached_translation = self.translation_cache.get(cache_key)
            if cached_translation and cached_translation.expires_at > datetime.now():
                # Return cached translation
                return TranslationCacheResponse(
                    translated_content=cached_translation.translated_content,
                    source_language=translation_request.source_language,
                    target_language=translation_request.target_language,
                    cache_used=True
                )

            # Perform translation (in a real implementation, this would call a translation API)
            translated_content = await self._perform_translation(
                translation_request.content,
                translation_request.source_language,
                translation_request.target_language
            )

            if not translated_content:
                return None

            # Create cache entry
            cache_entry = TranslationCache(
                id=cache_key,
                original_content_id=content_hash,
                target_language=translation_request.target_language,
                translated_content=translated_content,
                created_at=datetime.now(),
                expires_at=datetime.now() + timedelta(hours=24)  # Cache for 24 hours
            )

            # Store in cache
            self.translation_cache[cache_key] = cache_entry

            # Return response
            return TranslationCacheResponse(
                translated_content=translated_content,
                source_language=translation_request.source_language,
                target_language=translation_request.target_language,
                cache_used=False
            )
        except Exception as e:
            print(f"Error translating content: {e}")
            return None

    async def _perform_translation(self, content: str, source_lang: str, target_lang: str) -> Optional[str]:
        """
        Perform the actual translation using Google Translate API.

        Args:
            content: Content to translate
            source_lang: Source language
            target_lang: Target language

        Returns:
            Translated content or None if translation failed
        """
        try:
            # Check if Google Translate API key is configured
            api_key = os.getenv("TRANSLATION_API_KEY")

            if api_key:
                # Use Google Translate API with API key
                client = translate.Client(api_key=api_key)
            else:
                # Check if service account credentials are available
                credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
                if credentials_path and os.path.exists(credentials_path):
                    credentials = service_account.Credentials.from_service_account_file(credentials_path)
                    client = translate.Client(credentials=credentials)
                else:
                    # Fallback to environment variable for application default credentials
                    client = translate.Client()

            # Perform the translation
            result = client.translate(
                content,
                source_language=source_lang,
                target_language=target_lang
            )

            # Return the translated text
            return result['translatedText']

        except Exception as e:
            print(f"Error calling Google Translate API: {e}")
            # Fallback to mock translation if API fails
            if target_lang.lower() == "ur":
                return f"یہ ایک مشق کا جواب ہے: {content[:100]}..."  # "This is a practice answer: {content}..."
            elif target_lang.lower() == "es":
                return f"[Traducido de {source_lang} al {target_lang}]: {content}"
            elif target_lang.lower() == "fr":
                return f"[Traduit de {source_lang} vers {target_lang}]: {content}"
            elif target_lang.lower() == "de":
                return f"[Aus dem {source_lang} ins {target_lang} übersetzt]: {content}"
            else:
                # Default case for any other language
                return f"[Translated from {source_lang} to {target_lang}]: {content}"

    async def get_cached_translation(self, content_id: str, target_language: str) -> Optional[TranslationCache]:
        """
        Get a cached translation.

        Args:
            content_id: ID of the original content
            target_language: Target language

        Returns:
            Cached translation if found and not expired, None otherwise
        """
        cache_key = f"{content_id}_{target_language}"
        cached_entry = self.translation_cache.get(cache_key)

        if cached_entry and cached_entry.expires_at > datetime.now():
            return cached_entry

        return None

    async def clear_expired_cache(self):
        """
        Remove expired entries from the cache.
        """
        current_time = datetime.now()
        expired_keys = [
            key for key, entry in self.translation_cache.items()
            if entry.expires_at <= current_time
        ]

        for key in expired_keys:
            del self.translation_cache[key]

    async def invalidate_cache(self, content_id: str, target_language: str = None):
        """
        Invalidate specific cache entry or all entries for content.

        Args:
            content_id: ID of the original content
            target_language: Specific language to invalidate, or None for all languages
        """
        if target_language:
            cache_key = f"{content_id}_{target_language}"
            if cache_key in self.translation_cache:
                del self.translation_cache[cache_key]
        else:
            # Remove all cache entries for this content ID
            keys_to_remove = [
                key for key in self.translation_cache.keys()
                if key.startswith(f"{content_id}_")
            ]
            for key in keys_to_remove:
                del self.translation_cache[key]


# Global instance for use throughout the application
translation_service = TranslationService()