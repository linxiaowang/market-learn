import { buildCourseContextForAI, getCourse, getStage, type CourseStageId, type Question } from '#shared/curriculum'
import { callAICompletion, resolveAIConfig, type AIOverrideConfig } from '../../utils/ai'

interface QuizRequestBody {
  lessonSlug?: string
  stageId?: CourseStageId
  count?: number
  override?: AIOverrideConfig
}

export default defineEventHandler(async (event) => {
  const body = await readBody<QuizRequestBody>(event)
  const count = Math.min(Math.max(body?.count ?? 3, 1), 5)
  const config = resolveAIConfig(body?.override)

  let topicContext = '覆盖 K 线反转、经典图表形态、趋势与缠论结构、MACD 八大形态与黄金分割、威科夫量价周期、合约风控与仓位管理的综合实战题。'
  if (body?.lessonSlug) {
    const course = getCourse(body.lessonSlug)
    if (course) {
      topicContext = buildCourseContextForAI(course)
    }
  } else if (body?.stageId) {
    const stage = getStage(body.stageId)
    if (stage) {
      topicContext = `专项主题：${stage.title} — ${stage.description}`
    }
  }

  const systemPrompt = [
    '你是资深交易课程出题专家。请根据给定课程内容，生成高质量、贴近真实盘面情景的单项选择题。',
    '严格要求：',
    `1. 生成恰好 ${count} 道题目，每道题必须有 4 个选项（options 数组长度必须为 4）。`,
    '2. 题目应注重场景判断、风控逻辑、成立条件与常见陷阱，避免无意义的死记硬背。',
    '3. 严格返回合法 JSON 对象，格式为：{"questions":[{"prompt":"题干","options":["A选项","B选项","C选项","D选项"],"answerIndex":0,"explanation":"详细解析"}]}，不要输出任何额外 Markdown 代码块或解释文字。'
  ].join('\n')

  const raw = await callAICompletion(
    config,
    systemPrompt,
    [{ role: 'user', content: `请基于以下内容出 ${count} 道新题：\n\n${topicContext}` }],
    { temperature: 0.7, jsonMode: true }
  )

  const cleaned = raw.replace(/^```json\s*/i, '').replace(/^```\s*/i, '').replace(/```\s*$/i, '').trim()

  let parsed: { questions?: Array<Partial<Question>> }
  try {
    parsed = JSON.parse(cleaned) as { questions?: Array<Partial<Question>> }
  } catch {
    throw createError({ statusCode: 502, statusMessage: 'AI 返回的题目 JSON 解析失败，请重试。' })
  }

  const questions: Question[] = (parsed.questions ?? [])
    .filter(q => typeof q.prompt === 'string' && Array.isArray(q.options) && q.options.length === 4 && typeof q.answerIndex === 'number')
    .slice(0, count)
    .map((q, i) => ({
      id: `ai-${Date.now()}-${i}`,
      type: 'choice',
      prompt: q.prompt!.trim(),
      options: q.options!.map(o => String(o).trim()),
      answerIndex: Math.min(Math.max(Math.round(q.answerIndex!), 0), 3),
      explanation: String(q.explanation ?? '请结合本课结构与风控逻辑复盘。').trim()
    }))

  if (questions.length === 0) {
    throw createError({ statusCode: 502, statusMessage: 'AI 未生成有效题目，请重试。' })
  }

  return { questions, provider: config.provider, model: config.model }
})
