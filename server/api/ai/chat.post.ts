import { buildCourseContextForAI, getCourse } from '#shared/curriculum'
import { resolveAIConfig, streamAICompletion, type AIChatMessage, type AIOverrideConfig } from '../../utils/ai'

interface ChatRequestBody {
  messages: AIChatMessage[]
  lessonSlug?: string
  mode?: 'tutor' | 'vision' | 'explain'
  override?: AIOverrideConfig
}

function buildSystemPrompt(mode: ChatRequestBody['mode'], lessonSlug?: string): string {
  const base = [
    '你是「市场学 · Market Learn」的专属资深交易导师，精通日本蜡烛图、经典图表形态、道氏与缠论结构（分型/笔/线段/中枢）、MACD 顶底背离与八大形态、黄金分割测算、威科夫量价操盘法以及现代仓位风控。',
    '核心教学风格：',
    '1. 统一采用绿涨红跌口径，客观理性，拒绝喊单或保证收益。',
    '2. 任何形态或指标都强调「大周期环境 + 关键位置 + 成立条件 + 失效止损位」。',
    '3. 回复清晰分点、直击本质，必要时给出具体的价格数字案例或对比表。'
  ]

  if (mode === 'vision') {
    base.push(
      '\n当前任务：用户上传了一张 K 线/行情截图。请严格按「四维结构拆解框架」输出分析：',
      '① 市场环境与趋势结构（上升/下降/震荡、关键高低点、是否处于威科夫吸筹/派发阶段）',
      '② 关键位置与形态（显眼水平支撑阻力带、颈线、K 线组合或通道/形态）',
      '③ 动能与量价信号（如截图包含成交量/MACD/均线则一并解读，指出背离或努力与结果异常）',
      '④ 观察情景与风控失效位（给出看涨与看跌两套客观条件分支，并提示核心失效位，不给绝对喊单建议）。'
    )
  } else if (mode === 'explain') {
    base.push(
      '\n当前任务：针对用户的错题或难点概念做深度拆解，先指出常见思维误区，再用通俗逻辑与实盘例子讲透，最后给一句便于记忆的判断口诀。'
    )
  }

  if (lessonSlug) {
    const course = getCourse(lessonSlug)
    if (course) {
      base.push('\n以下是用户当前正在学习的课程上下文，请优先结合本课知识点回答：\n' + buildCourseContextForAI(course))
    }
  }

  return base.join('\n')
}

export default defineEventHandler(async (event) => {
  const body = await readBody<ChatRequestBody>(event)
  if (!body || !Array.isArray(body.messages) || body.messages.length === 0) {
    throw createError({ statusCode: 400, statusMessage: '缺少对话消息内容' })
  }

  const config = resolveAIConfig(body.override)
  const systemPrompt = buildSystemPrompt(body.mode, body.lessonSlug)

  setResponseHeaders(event, {
    'Content-Type': 'text/event-stream; charset=utf-8',
    'Cache-Control': 'no-cache, no-transform',
    'Connection': 'keep-alive',
    'X-Accel-Buffering': 'no'
  })

  const encoder = new TextEncoder()
  const stream = new ReadableStream({
    async start(controller) {
      try {
        await streamAICompletion(config, systemPrompt, body.messages, (delta) => {
          controller.enqueue(encoder.encode(`data: ${JSON.stringify({ delta })}\n\n`))
        })
        controller.enqueue(encoder.encode('data: [DONE]\n\n'))
      } catch (err: unknown) {
        const message = err instanceof Error ? err.message : 'AI 响应失败'
        controller.enqueue(encoder.encode(`data: ${JSON.stringify({ error: message })}\n\n`))
      } finally {
        controller.close()
      }
    }
  })

  return sendStream(event, stream)
})
