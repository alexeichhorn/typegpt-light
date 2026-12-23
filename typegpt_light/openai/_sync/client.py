from openai import AzureOpenAI, OpenAI, resources
from openai._compat import cached_property

from .chat_completion import TypeChatCompletion


class TypeChat(resources.chat.Chat):
    @cached_property
    def completions(self) -> TypeChatCompletion:
        return TypeChatCompletion(self._client)


class TypeOpenAI(OpenAI):
    @cached_property
    def chat(self) -> TypeChat:
        return TypeChat(self)


class TypeAzureOpenAI(AzureOpenAI, TypeOpenAI): ...
