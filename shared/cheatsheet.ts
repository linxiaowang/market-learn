export type CheatCategoryId = 'candlesticks' | 'patterns' | 'structure' | 'macd' | 'wyckoff'

export interface CheatItem {
  id: string
  category: CheatCategoryId
  name: string
  alias?: string
  bias: 'bullish' | 'bearish' | 'neutral'
  condition: string
  signal: string
  invalidation: string
  lessonSlug: string
  figure?: string
}

export const CHEAT_CATEGORIES: Array<{ id: CheatCategoryId, title: string, subtitle: string }> = [
  { id: 'candlesticks', title: 'K 线反转速查', subtitle: '单根 / 双根 / 三根核心蜡烛形态' },
  { id: 'patterns', title: '经典图表形态', subtitle: '反转颈线与中继整理目标测算' },
  { id: 'structure', title: '趋势与缠论结构', subtitle: '1-2-3 准则、分型、笔线段与中枢' },
  { id: 'macd', title: 'MACD 八大形态与背离', subtitle: '零轴上下经典动能结构' },
  { id: 'wyckoff', title: '威科夫周期事件', subtitle: '吸筹与派发关键量价节点' }
]

export const CHEAT_ITEMS: CheatItem[] = [
  // Candlesticks
  {
    id: 'cs-hammer',
    category: 'candlesticks',
    name: '锤头线（Hammer）',
    alias: '底部长下影',
    bias: 'bullish',
    condition: '出现在一段明确下跌之后，下影线至少为实体的 2 倍，上影线极短或无。',
    signal: '盘中空头砸盘被买盘强力收回，若下一根阳线收在锤头实体上方则确认度大增。',
    invalidation: '收盘跌破锤头线最低点，说明下方承接失效。',
    lessonSlug: 'single-reversal-candles',
    figure: '/figures/s1-l2-single-reversals.svg'
  },
  {
    id: 'cs-shooting-star',
    category: 'candlesticks',
    name: '流星线（Shooting Star）',
    alias: '倒锤头高位版',
    bias: 'bearish',
    condition: '出现在一段上涨后的高位或强阻力位，上影线 ≥ 实体 2 倍，实体偏小。',
    signal: '多头上攻遭遇集中抛压被打回，配合高位放量更可靠。',
    invalidation: '后续阳线实体收于流星线最高点之上。',
    lessonSlug: 'single-reversal-candles',
    figure: '/figures/s1-l2-single-reversals.svg'
  },
  {
    id: 'cs-hanging-man',
    category: 'candlesticks',
    name: '吊颈线（Hanging Man）',
    alias: '高位长下影',
    bias: 'bearish',
    condition: '与锤头形状相同，但出现在持续上涨的高位区域。',
    signal: '盘中曾出现剧烈抛售，必须等下一根阴线收于吊颈实体下方才确认转空。',
    invalidation: '次根 K 线直接创出新高并站稳。',
    lessonSlug: 'single-reversal-candles',
    figure: '/figures/s1-l2-single-reversals.svg'
  },
  {
    id: 'cs-doji',
    category: 'candlesticks',
    name: '十字星 / 墓碑 / T 字线',
    alias: '多空犹豫信号',
    bias: 'neutral',
    condition: '开盘价与收盘价几乎重合，出现在趋势末端或关键支撑阻力位才具警示意义。',
    signal: '长腿十字代表剧烈分歧；高位墓碑十字偏空，低位 T 字（蜻蜓）十字偏多。',
    invalidation: '横盘震荡中频繁出现的十字星没有方向含义，顺势突破其高低点即可判定。',
    lessonSlug: 'single-reversal-candles',
    figure: '/figures/s1-l2-doji-family.svg'
  },
  {
    id: 'cs-engulfing',
    category: 'candlesticks',
    name: '吞没形态（Engulfing）',
    alias: '阳包阴 / 阴包阳',
    bias: 'neutral',
    condition: '两根颜色相反的 K 线，后一根实体完全包住前一根实体（趋势末端最有效）。',
    signal: '主导权瞬间易手，放量吞没是强反转触发信号。',
    invalidation: '价格反向吞回吞没 K 线的起涨/起跌极值点。',
    lessonSlug: 'multi-candle-reversals',
    figure: '/figures/s1-l3-engulfing-piercing.svg'
  },
  {
    id: 'cs-dark-cloud-piercing',
    category: 'candlesticks',
    name: '乌云盖顶 / 刺透形态',
    alias: '50% 穿透法则',
    bias: 'neutral',
    condition: '趋势末端两根反向 K 线，第二根收盘必须深入第一根实体 50% 以上。',
    signal: '乌云盖顶为顶部看跌预警，刺透（斩回线）为底部看涨反击，穿透越深越强。',
    invalidation: '穿透不足 50% 往往只是中继停顿；突破第一根极值即失效。',
    lessonSlug: 'multi-candle-reversals',
    figure: '/figures/s1-l3-engulfing-piercing.svg'
  },
  {
    id: 'cs-stars',
    category: 'candlesticks',
    name: '启明星 / 黄昏星',
    alias: '三根星线反转',
    bias: 'neutral',
    condition: '第一根顺势大实体 + 中间小实体星线（犹豫）+ 第三根反向大实体深入第一根内部。',
    signal: '完整的动能衰竭与反向接管三步曲，第三根收盘确认后信号成立。',
    invalidation: '跌破启明星最低点或突破黄昏星最高点。',
    lessonSlug: 'multi-candle-reversals',
    figure: '/figures/s1-l3-morning-evening-star.svg'
  },
  {
    id: 'cs-harami-tweezers',
    category: 'candlesticks',
    name: '孕线与平头形态',
    alias: 'Harami / Tweezers',
    bias: 'neutral',
    condition: '孕线为后根小实体被前根大实体包容；平头为相邻两根高点或低点几乎齐平。',
    signal: '孕线代表原趋势刹车（需等突破母线方向），平头代表关键价位多次受阻或受撑。',
    invalidation: '价格延续原方向突破母线或平头极值。',
    lessonSlug: 'advanced-candle-signals',
    figure: '/figures/s1-l4-harami-tweezers.svg'
  },

  // Patterns
  {
    id: 'pt-hs',
    category: 'patterns',
    name: '头肩顶 / 头肩底',
    alias: 'Head & Shoulders',
    bias: 'neutral',
    condition: '三峰（或三谷），中间头部最深/最高，左右肩大致对称，连接两回调点形成颈线。',
    signal: '实体有效突破颈线（常伴回抽确认）成立，理论目标空间约 1H–1.5H。',
    invalidation: '价格强势重新站回颈线内侧并突破右肩极值。',
    lessonSlug: 'top-reversal-patterns',
    figure: '/figures/s2-l1-top-reversals.svg'
  },
  {
    id: 'pt-double',
    category: 'patterns',
    name: '双重顶（M头）/ 双重底（W底）',
    alias: 'Double Top / Bottom',
    bias: 'neutral',
    condition: '两峰/两谷大致处于同一区域，第二峰常伴随成交量萎缩或指标背离。',
    signal: '突破中间回调极值（颈线）确认，最小理论目标为形态高度 1H。',
    invalidation: '未破颈线前只是箱体震荡，不可提前当反转重仓。',
    lessonSlug: 'bottom-reversal-patterns',
    figure: '/figures/s2-l2-bottom-reversals.svg'
  },
  {
    id: 'pt-triangle-flag',
    category: 'patterns',
    name: '三角形与旗形',
    alias: '主趋势中继',
    bias: 'neutral',
    condition: '出现在急涨或急跌之后；旗形为反向微倾平行通道，三角形为波动收敛。',
    signal: '顺主趋势放量突破边界线为买/卖点，理论目标常参考旗杆高度或形态开口高度 H。',
    invalidation: '突破后迅速跌回形态内部且反向破边（假突破）。',
    lessonSlug: 'continuation-triangles-flags',
    figure: '/figures/s2-l3-triangles-flags.svg'
  },
  {
    id: 'pt-wedge-rect',
    category: 'patterns',
    name: '楔形、矩形与 ABC 之字形',
    alias: 'Wedge / Box / Zigzag',
    bias: 'neutral',
    condition: '上升趋势中的下降楔形偏看涨；下降趋势中的上升楔形偏看跌；ABC 回调常落于 0.382–0.618。',
    signal: '楔形突破收敛边、矩形突破箱体边并回踩不破为高胜率介入点。',
    invalidation: '跌回箱体中轴或反向跌破楔形另一边。',
    lessonSlug: 'wedges-rectangles-pro-patterns',
    figure: '/figures/s2-l4-wedges-zigzag.svg'
  },

  // Structure
  {
    id: 'st-123',
    category: 'structure',
    name: '趋势反转 1-2-3 准则',
    alias: 'Victor 1-2-3',
    bias: 'neutral',
    condition: '① 趋势线被有效突破；② 上升不再创新高（或下降不再创新低）；③ 跌破前一个回调低点（或突破前一个反弹高点）。',
    signal: '满足全部三步确认趋势反转；第 2 步出现 2B 假突破可作左侧预警。',
    invalidation: '在第 3 步确认前创出顺原趋势的新高/新低。',
    lessonSlug: 'trend-reversal-123',
    figure: '/figures/s3-l3-123-rule.svg'
  },
  {
    id: 'st-chan-fractal',
    category: 'structure',
    name: '缠论分型、笔与线段',
    alias: '包含合并 → 分型 → 笔',
    bias: 'neutral',
    condition: '先对包含关系 K 线按方向合并；相邻三 K 线高点最高且低点最高为顶分型（反之底分型）；顶底间至少隔一根独立 K 线成一笔；至少三笔重叠成线段。',
    signal: '把杂乱波动标准化为清晰波段，避免主观乱画拐点。',
    invalidation: '新分型被反向突破或线段被特征序列分型破坏。',
    lessonSlug: 'chan-structure-entanglement',
    figure: '/figures/s3-l4-chan-structure.svg'
  },
  {
    id: 'st-chan-pivot',
    category: 'structure',
    name: '缠论中枢与三类买卖点',
    alias: 'ZG / ZD 与一二三买',
    bias: 'neutral',
    condition: '至少三段连续次级别走势重叠区间构成中枢（上沿 ZG，下沿 ZD）。单中枢为盘整，两同向不重叠中枢为趋势。',
    signal: '一买：下跌趋势背驰点；二买：一买反弹后次级别回踩不破前低；三买：向上离开中枢后回踩不进 ZG。',
    invalidation: '三买回踩跌回 ZG 下方（中枢扩展/升级），原强势逻辑失效。',
    lessonSlug: 'chan-structure-entanglement',
    figure: '/figures/s3-l4-chan-pivot.svg'
  },

  // MACD
  {
    id: 'mc-divergence',
    category: 'macd',
    name: 'MACD 顶底背离（梯形理论）',
    alias: '价格与动能背驰',
    bias: 'neutral',
    condition: '顶背离：价格创新高而 DIF/柱状图高点降低；底背离：价格创新低而指标低点抬高。连线呈梯形。',
    signal: '趋势动能衰减的强预警，需配合结构破位或二次金叉/死叉触发执行。',
    invalidation: '强趋势中出现连续钝化与指标修复，切忌仅凭单次背离逆势摸顶。',
    lessonSlug: 'macd-and-divergence',
    figure: '/figures/s4-l2-macd-divergence.svg'
  },
  {
    id: 'mc-foshou',
    category: 'macd',
    name: '佛手向上 / 空中缆绳',
    alias: '零轴上洗盘不死叉',
    bias: 'bullish',
    condition: 'DIF 与 DEA 金叉上行后随回调向 DEA 靠拢（甚至粘合一线），但未死叉即再次发散向上。',
    signal: '多头趋势中的强势洗盘结束信号，配合均线多头排列胜率更高。',
    invalidation: 'DIF 向下击穿零轴并破坏前低结构。',
    lessonSlug: 'eight-macd-patterns',
    figure: '/figures/s4-l3-macd-8-patterns-top.svg'
  },
  {
    id: 'mc-cablecar',
    category: 'macd',
    name: '空中缆车 / 漫步青云',
    alias: '零轴附近再金叉',
    bias: 'bullish',
    condition: '空中缆车：零轴上方死叉但不下穿零轴，很快再次金叉；漫步青云：零轴上死叉下穿后迅速回到零轴上再金叉。',
    signal: '上升途中的充分换手整固，重新金叉放量时重启主升。',
    invalidation: '再次金叉后迅速失败并跌破回调低点。',
    lessonSlug: 'eight-macd-patterns',
    figure: '/figures/s4-l3-macd-8-patterns-top.svg'
  },
  {
    id: 'mc-duck-swan',
    category: 'macd',
    name: '小鸭出水 / 天鹅展翅',
    alias: '零轴下筑底转强',
    bias: 'bullish',
    condition: '零轴下方金叉后回调：小鸭出水短暂死叉后二次金叉；天鹅展翅靠拢 DEA 不死叉直接向上发散。',
    signal: '抛压枯竭、主力左侧建仓的底部结构，适合结合支撑位轻仓试错。',
    invalidation: '跌破前低且 MACD 柱状图再度放大创深。',
    lessonSlug: 'eight-macd-patterns',
    figure: '/figures/s4-l3-macd-8-patterns-bottom.svg'
  },
  {
    id: 'mc-seabed',
    category: 'macd',
    name: '海底电缆 / 海底捞月',
    alias: '长周期底部粘合与二金叉',
    bias: 'bullish',
    condition: '海底电缆：零轴下运行较久后两线长时间粘合再向上发散；海底捞月：零轴下明确二次金叉形成底背离。',
    signal: '漫长下跌后的筑底完成信号，待突破底部箱体或站稳关键均线确认。',
    invalidation: '粘合后向下发散破位。',
    lessonSlug: 'eight-macd-patterns',
    figure: '/figures/s4-l3-macd-8-patterns-bottom.svg'
  },

  // Wyckoff
  {
    id: 'wk-spring',
    category: 'wyckoff',
    name: '弹簧效应（Spring）',
    alias: '底部假跌破洗盘',
    bias: 'bullish',
    condition: '吸筹区间 Phase C 中，价格快速跌破支撑区扫掉止损后迅速收回区间内。',
    signal: '测试下方已无跟风抛压（最好缩量二次测试），是高盈亏比右侧起爆前兆。',
    invalidation: '放量砸穿后无力收回区间，说明是真破位而非吸筹。',
    lessonSlug: 'wyckoff-accumulation-distribution',
    figure: '/figures/s5-l2-wyckoff-events.svg'
  },
  {
    id: 'wk-utad',
    category: 'wyckoff',
    name: '上冲回落（UTAD）',
    alias: '顶部假突破诱多',
    bias: 'bearish',
    condition: '派发区间 Phase C 中，价格突破阻力区制造突破假象，吸引追多盘后迅速跌回区间内。',
    signal: '主力借突破流动性完成最后派发，跌破冰线（SOW）与弱反弹（LPSY）为确认做空区。',
    invalidation: '突破后放量站稳阻力上方并形成强势回踩（变成 SOS）。',
    lessonSlug: 'wyckoff-accumulation-distribution',
    figure: '/figures/s5-l2-wyckoff-events.svg'
  },
  {
    id: 'wk-sos-lps',
    category: 'wyckoff',
    name: '强势信号（SOS）与最后支撑点（LPS）',
    alias: '吸筹突破与回踩',
    bias: 'bullish',
    condition: '价格带量长阳突破吸筹区间上沿（SOS），随后缩量小幅回踩支撑不破（LPS）。',
    signal: '确认需求完全接管市场，进入拉升阶段（Markup），是最稳健的右侧加仓点。',
    invalidation: '回踩放量跌回吸筹区间中下部。',
    lessonSlug: 'wyckoff-accumulation-distribution',
    figure: '/figures/s5-l2-wyckoff-events.svg'
  }
]
