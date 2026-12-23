from openai import AsyncAzureOpenAI, AsyncOpenAI, resources
from openai._compat import cached_property

from .chat_completion import AsyncTypeChatCompletion


class AsyncTypeChat(resources.chat.AsyncChat):
    @cached_property
    def completions(self) -> AsyncTypeChatCompletion:
        return AsyncTypeChatCompletion(self._client)


class AsyncTypeOpenAI(AsyncOpenAI):
    @cached_property
    def chat(self) -> AsyncTypeChat:
        return AsyncTypeChat(self)


class AsyncTypeAzureOpenAI(AsyncAzureOpenAI, AsyncTypeOpenAI): ...
