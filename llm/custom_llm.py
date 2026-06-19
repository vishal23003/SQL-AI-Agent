import requests

from typing import List, Optional, Any

from langchain_core.language_models.chat_models import BaseChatModel

from langchain_core.messages import (
    BaseMessage,
    AIMessage,
    HumanMessage,
    SystemMessage
)

from langchain_core.outputs import (
    ChatResult,
    ChatGeneration
)

from config import config


def convert_messages(messages):

    result = []

    for msg in messages:

        if isinstance(msg, HumanMessage):

            role = "user"

        elif isinstance(msg, AIMessage):

            role = "assistant"

        elif isinstance(msg, SystemMessage):

            role = "system"

        else:

            role = "user"

        result.append({
            "role": role,
            "content": str(msg.content)
        })

    return result


class CustomChatLLM(BaseChatModel):

    base_url: str = config.LLM_BASE_URL

    model: str = config.LLM_MODEL

    max_tokens: int = config.LLM_MAX_TOKENS

    temperature: float = 0

    timeout: int = 60

    @property
    def _llm_type(self):

        return "custom"

    def _generate(
        self,
        messages: List[BaseMessage],
        stop: Optional[List[str]] = None,
        **kwargs: Any,
    ) -> ChatResult:

        url = f"{self.base_url}/chat/completions"

        payload = {

            "model": self.model,

            "messages": convert_messages(messages),

            "max_tokens": self.max_tokens,

            "temperature": self.temperature

            # IMPORTANT:
            # REMOVE ALL STOP TOKENS
        }

        print("=" * 60)
        print("REQUEST PAYLOAD:")
        print(payload)

        response = requests.post(
            url,
            json=payload,
            timeout=self.timeout
        )

        print("=" * 60)
        print("STATUS CODE:")
        print(response.status_code)

        print("=" * 60)
        print("RAW RESPONSE:")
        print(response.text)

        response.raise_for_status()

        data = response.json()

        content = ""

        if (
            "choices" in data
            and len(data["choices"]) > 0
        ):

            choice = data["choices"][0]

            if "message" in choice:

                content = choice["message"].get(
                    "content",
                    ""
                )

        elif "response" in data:

            content = data["response"]

        elif "content" in data:

            content = data["content"]

        elif "text" in data:

            content = data["text"]

        content = str(content).strip()

        print("=" * 60)
        print("FINAL CONTENT:")
        print(repr(content))
        print("=" * 60)

        return ChatResult(
            generations=[
                ChatGeneration(
                    message=AIMessage(
                        content=content
                    )
                )
            ]
        )

    @property
    def _identifying_params(self):

        return {
            "model": self.model,
            "base_url": self.base_url
        }