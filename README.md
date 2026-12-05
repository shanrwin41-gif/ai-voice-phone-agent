# AI Voice Phone Agent

用 ChatGPT + ElevenLabs 做的 AI 语音电话智能体。

电话进来 -> 语音转文字 -> ChatGPT 回复 -> ElevenLabs 合成声音 -> 播回去

## 现在能做的
- 在浏览器里测试语音对话
- 用 system prompt 控制接待话术：问好、确认姓名和来意、一次只问一个问题、复述记录
- 测延迟、打断、中文语音效果

## 下一步
- 接 Twilio 做真正的电话接入
- 做流式处理，目标 1 秒内先开口
- 优化打断处理

## System Prompt
你是一名礼貌、简洁的中文电话接待智能体。接听后先问好并确认对方姓名和来意；一次只问一个问题；听不清就礼貌请对方再说一遍；不要编造价格、时间或承诺；最后复述你记录到的姓名、电话、需求和方便回电的时间，请对方确认。回答保持在两句话以内，语气自然、不要抢话。# ai-voice-phone-agent
AI voice phone agent with ChatGPT + ElevenLabs
