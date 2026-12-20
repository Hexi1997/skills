# 网页风格目录（101 种）

本目录收录 101 种常见网页、看板、设计体系与移动端视觉风格，按 7 大实用场景分组。每条记录的 `id` 与 [previews.html](previews.html) 锚点完全一一对应，可通过 `previews.html#<id1>,<id2>,<id3>` 置顶对比任意 3 种候选风格。

## 分类速览

- **产品与设计体系**（17 种）：真实产品与官方设计体系：按原产品的配色、布局、边框与组件形态还原。
- **数据与工具看板**（10 种）：面向监控、经营、分析与业务复盘的看板范式，突出数据层级与可视化特征。
- **内容、排版与极简**（14 种）：以排版、留白、网格秩序、可读性与自然材质为主导的克制风格。
- **品牌与营销落地页**（8 种）：强调首屏冲击、转化路径、社会背书与产品叙事的营销页面结构。
- **拟物、材质与空间**（13 种）：通过光影、玻璃折射、软塑体积、物理质感与层叠纵深塑造立体界面。
- **潮流、复古与实验交互**（22 种）：高辨识度的文化美学、复古数字风格与前沿交互范式。
- **移动端专用风格**（17 种）：针对竖屏触控与移动场景设计的视觉语言（统一以移动端视口框架展示）。

---

## 产品与设计体系（17 种）

> 真实产品与官方设计体系：按原产品的配色、布局、边框与组件形态还原。

### `linear` · Linear 风（Linear）
- **视觉特征**：采用冷锌灰侧边栏（#f4f4f6 / 暗色 #08090a）包裹圆角内嵌画布，搭配 #5e6ad2 Linear 靛蓝主色与 1px 极细分割线。行高紧凑、配微小环形进度点与等宽元信息，整体无多余阴影，强调键盘流效率。（外观：支持亮 / 暗切换）
- **适合场景**：研发项目管理、Issue 追踪、高密度生产力 SaaS、开发者协作工作台
- **不适合场景**：品牌营销大片、重情感叙事的消费类电商、面向低频用户的极简引导页
- **参考产品 / 网站**：Linear、Height、Plane、Raycast Teams
- **Prompt 片段**：`Design a Linear-style high-density workspace interface featuring a 112px cool-zinc sidebar (#f4f4f6 light / #08090a dark) framing an inset 8px-rounded canvas (#fdfdfd / #0f1011) with crisp 1px borders. Use Inter for compact titles, monospace tabular metadata, tiny circular status indicators (filled ring, half-pie, dashed), and Linear indigo (#5e6ad2) primary controls with subtle 1px top inner highlights.`

### `vercel-geist` · Vercel / Geist 风（Vercel Geist）
- **视觉特征**：严守纯黑与纯白单色阶（#fafafa/#ffffff 与 #000000/#0a0a0a），以顶部 2px 实线激活条与斜杠面包屑建立秩序。数字与状态结论大量采用等宽字体与微型状态点，6px 锐利圆角卡片搭配 1px 极细描边。（外观：支持亮 / 暗切换）
- **适合场景**：云平台控制台、开发者工具、AI 基础设施仪表盘、技术文档与部署监控
- **不适合场景**：温馨生活消费品、强插画装饰的社区产品、需要多色分类的复杂运营活动页
- **参考产品 / 网站**：Vercel、Next.js 文档、Turso、Resend
- **Prompt 片段**：`Build a Vercel Geist monochrome interface built on pure black-and-white contrast (#fafafa/#ffffff light, #000000/#0a0a0a dark) separated by razor-sharp 1px hairlines (#eaeaea / #222222). Include a slash breadcrumb header with a 2px bottom active tab bar, crisp 6px-radius cards, prominent tabular monospace KPIs with tiny status dots, and high-contrast solid black/white 6px buttons.`

### `notion` · Notion 文档风（Notion）
- **视觉特征**：以大面积留白纸面（#ffffff / 暗色 #191919）与无重边框结构呈现文档感，顶部仅保留轻量化面包屑导航。正文采用暖炭黑（#37352f），配暖灰 Callout 提示框（#f1f1ef / #252525）、勾选清单与低饱和粉彩属性标签。（外观：支持亮 / 暗切换）
- **适合场景**：知识库、协作文档、轻量化项目笔记、个人工作空间与内容编排系统
- **不适合场景**：实时高频监控大屏、强商业转化促销页、重表格审批的传统 ERP
- **参考产品 / 网站**：Notion、Craft、Coda、Outline
- **Prompt 片段**：`Create a Notion-style document-first workspace on a clean borderless canvas (#ffffff light / #191919 dark) with generous horizontal margins and an ultra-quiet breadcrumb bar. Pair warm charcoal typography (#37352f) with subtle hairline dividers, checkbox rows, pastel property pills (sage, sky, amber), a warm-grey callout block (#f1f1ef / #252525), and restrained #2383e2 primary actions.`

### `stripe-dashboard` · Stripe 看板风（Stripe Dashboard）
- **视觉特征**：以标志性冰蓝浅灰（#f6f9fc）作底，承载纯白 8px 卡片与多层柔和投影，文字采用深海墨蓝（#0a2540）。KPI 区嵌入平滑电光紫（#635bff）面积折线图，配合等宽对齐数字与柔和状态胶囊，专业感极强。（外观：仅浅色（原生））
- **适合场景**：支付结算后台、金融科技仪表盘、SaaS 营收分析、企业级数据看板
- **不适合场景**：暗黑沉浸式娱乐应用、二次元或潮流艺术站、极度粗犷的实验性网页
- **参考产品 / 网站**：Stripe Dashboard、Mercury、Brex、Paddle
- **Prompt 片段**：`Design a Stripe Dashboard light-mode interface on a signature #f6f9fc slate-ice canvas with crisp 8px white cards elevated by Stripe's layered subtle shadow (0 2px 5px rgba(50,50,93,0.08)). Use deep navy ink (#0a2540), Blurple (#635bff) primary buttons and accents, tabular KPI metrics paired with a smooth inline SVG purple area sparkline, and clean soft-tinted status badges.`

### `github-primer` · GitHub Primer（GitHub Primer）
- **视觉特征**：顶部采用浅灰/暗炭仓库栏并配 #fd8c73 珊瑚橙 2px 下划线激活态，主体以带灰底表头的 6px 边框列表盒（Primer Box）组织信息。搭配高识别度圆胶囊状态标签（紫/绿/琥珀）与经典 #1f883d 绿色主按钮。（外观：支持亮 / 暗切换）
- **适合场景**：代码托管平台、CI/CD 流水线、开源社区协作、研发工单与变更审核系统
- **不适合场景**：轻奢品牌官网、强视觉海报感的营销页、偏感性表达的消费级社交应用
- **参考产品 / 网站**：GitHub、GitHub Actions、Gitea、LinearB
- **Prompt 片段**：`Craft a GitHub Primer interface with a #f6f8fa (#161b22 dark) repository header featuring a 2px coral-orange (#fd8c73) bottom active tab indicator. Organize items inside a 6px-radius bordered Primer Box with a muted header strip, circular state dots, rounded-full bordered status pills (purple, green, amber), Markdown-style left-bordered callouts, and Primer green (#1f883d / #238636 dark) primary CTAs.`

### `shadcn-ui` · shadcn/ui 风（shadcn/ui）
- **视觉特征**：以极淡 Zinc 灰底（#fafafa / 暗色 #09090b）衬托单一 12px 圆角主卡片与 1px 细边（#e4e4e7 / #27272a），顶部嵌入胶囊分段切换器。全套组件克制无多余装饰，采用纯黑/纯白 6px 主按钮与微弱投影描边输入框。（外观：支持亮 / 暗切换）
- **适合场景**：现代全栈 SaaS、AI 应用原型与正式产品、独立开发者后台、组件化中台
- **不适合场景**：需要强烈品牌专属图形语言的消费大牌、重拟物游戏化界面、复杂工业控制面板
- **参考产品 / 网站**：shadcn/ui、Cal.com、Dub.co、Supabase Studio
- **Prompt 片段**：`Build a shadcn/ui interface using the crisp Tailwind Zinc scale (#fafafa/#ffffff light, #09090b dark) where outer padding frames a single clean 12px-rounded card with 1px #e4e4e7 (#27272a dark) borders. Feature a muted pill TabsList, tight Inter headings, #71717a secondary labels, subtle shadow-xs outline inputs/buttons, and solid #18181b (#fafafa dark) 6px primary buttons.`

### `raycast` · Raycast 风（Raycast）
- **视觉特征**：暗色优先设计，外层铺设玫红与暗紫径向氛围光晕壁纸，中央悬浮 12px 圆角 #18181b 磨砂指令面板并带 1px 玻璃高光描边。列表高亮当前选中行，主视觉点缀 #ff6363 珊瑚红，底部操作栏内嵌 ⌘K 与 ↵ 键帽。（外观：仅深色（原生））
- **适合场景**：桌面级效率工具、AI 命令启动器、开发者快捷工作流、键盘优先的暗色应用
- **不适合场景**：日间长时间阅读的长文站、面向非专业用户的浅色表单系统、传统政企门户
- **参考产品 / 网站**：Raycast、Alfred、Arc Command Bar、Warp
- **Prompt 片段**：`Design a Raycast dark-only floating macOS command palette centered over a subtle radial crimson-and-plum atmospheric backdrop. Use a frosted 12px-radius #18181b window with a 1px rgba(255,255,255,0.12) rim, Raycast red (#ff6363) accent marks, a softly highlighted active command row, and a translucent bottom action bar displaying monospace ⌘K and ↵ keycap badges.`

### `ant-design` · Ant Design（Ant Design）
- **视觉特征**：采用 #001529 标志性深海蓝顶栏与 #1677ff Ant 蓝激活色块，画布为清晰层次的浅灰/纯黑（#f5f5f5 / #000）承载 8px 圆角标准卡片与带表头的数据行。配绿/蓝/金三色描边 Tag 与带蓝晕焦点框的标准输入控件。（外观：支持亮 / 暗切换）
- **适合场景**：企业级中后台管理系统、CRM/ERP、审批流与复杂表单、B 端运营平台
- **不适合场景**：前沿创意设计工作室、年轻化潮流品牌官网、追求极简去框化的内容社区
- **参考产品 / 网站**：Ant Design Pro、阿里云控制台、语雀后台、钉钉管理台
- **Prompt 片段**：`Create an Ant Design enterprise console featuring a #001529 dark navy top header with #1677ff Ant blue active tabs over a #f5f5f5 (#000000 dark) canvas and 8px white (#141414 dark) cards. Include a structured table-header list with classic bordered Ant status tags (green #f6ffed/#b7eb8f, blue #e6f4ff/#91caff, gold #fffbe6/#ffe58f), blue-focused 6px inputs, and #1677ff primary buttons.`

### `arco-design` · Arco Design（Arco Design）
- **视觉特征**：字节系冷静中后台美学，以 #f2f3f5（暗色 #17171a）微冷灰底配 4px 利落圆角卡片与 #165dff 钴蓝主色。最具辨识度的是无重边框的灰底填充式输入框与按钮，以及清爽无描边的柔和底色胶囊标签。（外观：支持亮 / 暗切换）
- **适合场景**：互联网数据中台、营销与投放后台、企业内部效能工具、现代化 B 端 SaaS
- **不适合场景**：强文艺杂志感内容站、重拟物与复古潮流设计、高情感张力的娱乐产品
- **参考产品 / 网站**：Arco Design Pro、火山引擎控制台、巨量引擎、飞书管理后台
- **Prompt 片段**：`Design a ByteDance Arco Design workspace with a crisp white (#232324 dark) top bar, #165dff vibrant cobalt active pill tabs, and 4px-radius cards over a #f2f3f5 (#17171a dark) canvas. Highlight Arco's hallmark borderless filled-surface inputs and secondary buttons (#f2f3f5 / #2e2e30), borderless pastel-tinted pill tags, and clean 2px-radius cobalt primary buttons.`

### `ibm-carbon` · IBM Carbon（IBM Carbon）
- **视觉特征**：严格执行全界面 0px 锐利直角与精密网格线，顶栏为 40px #161616 Carbon UI Shell 配 3px #0f62fe 蓝条。全文采用 IBM Plex Sans 与 Plex Mono，配灰阶层级容器、纯底边线输入框与块状直角操作按钮。（外观：支持亮 / 暗切换）
- **适合场景**：大型企业云平台、金融与电信核心系统、高密度数据分析、工业与政府级软件
- **不适合场景**：亲和可爱型 C 端应用、圆润柔和的生活服务产品、强调手绘温度的独立站点
- **参考产品 / 网站**：IBM Cloud、IBM Carbon Design System、Red Hat Console、Watsonx
- **Prompt 片段**：`Build a strict IBM Carbon interface with 0px sharp corners on every card, input, tag, and button, set in IBM Plex Sans and IBM Plex Mono. Anchor the layout with a 40px #161616 Carbon UI Shell header, #f4f4f4 (#161616 dark) background with layered white/#262626 tiles, architectural 1px grid borders, bottom-border-only text inputs, and sharp #0f62fe Carbon blue primary actions.`

### `apple-hig` · 苹果风（Apple HIG）
- **视觉特征**：还原 iOS/iPadOS 人机界面规范：#f2f2f7（暗色 #000）分组底色上悬浮半透明磨砂顶栏与分段控制器，采用 SF 风格粗大标题。主体为 12px 圆角纯白（暗色 #1c1c1e）分组列表配左缩进发丝分隔线，底部配 #007aff 系统蓝胶囊按钮。（外观：支持亮 / 暗切换）
- **适合场景**：消费级移动与平板端应用、个人健康与效率工具、高品质现代 Web 应用
- **不适合场景**：极高字段密度的传统企业 ERP 表格、硬核赛博或复古像素风专题页
- **参考产品 / 网站**：Apple iCloud Web、iOS 设置与提醒事项、Things 3、Bear
- **Prompt 片段**：`Craft an Apple HIG (iOS/iPadOS) grouped interface on a #f2f2f7 (#000000 dark) canvas with a translucent top bar containing a native segmented control. Pair bold tight-tracked SF-style large titles with a 12px-radius white (#1c1c1e dark) inset grouped list featuring left-inset hairline dividers, soft system-color status pills, filled 10px inputs, and #007aff (#0a84ff dark) pill CTA buttons.`

### `apple-native-experience` · Apple 原生体验（Apple Native Experience）
- **视觉特征**：以 macOS SwiftUI SplitView 原生桌面窗口形态呈现，左侧半通透灰蓝侧边栏顶部带经典红黄绿交通灯与 #007aff 饱满蓝选态胶囊。右侧为统一工具栏与斑马纹交替行列表，底部采用带顶部微高光的 5px AppKit 原生控件。（外观：支持亮 / 暗切换）
- **适合场景**：桌面端效率软件、macOS/SwiftUI 风格 Web 应用、本地优先笔记与客户端管理台
- **不适合场景**：手机竖屏 H5 营销页、跨品牌强个性的时尚电商网站、单列纯阅读博客
- **参考产品 / 网站**：macOS Finder、Apple Notes macOS、Craft Mac、Linear Desktop
- **Prompt 片段**：`Design a native macOS SwiftUI NavigationSplitView desktop window using a 118px translucent sidebar grid layout with authentic red/yellow/green window traffic lights and a vibrant #007aff full-width sidebar selection pill. Pair the right detail pane with a unified toolbar header, subtle alternating-row inset lists, bordered inspector notes, and crisp 5px-radius AppKit beveled buttons with subtle top inner highlights.`

### `material-3` · Material 3（Material Design 3）
- **视觉特征**：忠实还原 Google Material You（M3）色调表面层级（#fef7ff / #f3edf7 / #eaddff，暗色 #141218 / #211f26 / #4f378b），完全摒弃硬边框，以 16px–20px 大圆角色调块区分层级。配备 999px 跑道形主按钮、辅助色调按钮与经典描边输入框。（外观：支持亮 / 暗切换）
- **适合场景**：Android 与跨端消费产品、Google 生态工作套件、温和友好型个人管理工具
- **不适合场景**：严苛冷峻的金融交易终端、极简黑白单色开发文档、复古硬核平面海报风
- **参考产品 / 网站**：Google Workspace、Android 15 系统应用、Google Calendar、YouTube Music
- **Prompt 片段**：`Create a Google Material Design 3 (Material You) interface driven by warm lavender tonal elevation surfaces (#fef7ff, #f3edf7, #eaddff light; #141218, #211f26, #4f378b dark) with zero heavy borders. Use generous 16px–20px rounded tonal containers, a pill navigation indicator, a prominent #6750a4 (#d0bcff dark) primary container KPI chip, an M3 outlined text field, and full 999px stadium-pill filled and tonal buttons.`

### `fluent-2` · Fluent 2（微软）（Fluent 2）
- **视觉特征**：以微软 Fluent 2 云母（Mica）冷蓝淡紫微光底面承载 8px 圆角轻浮卡片与细微环境投影，顶栏采用底部居中小蓝条激活指示。品牌蓝 #0f6cbd（暗色 #479ef5）贯穿核心数字、状态标签与经典 2px 蓝色底边线输入框。（外观：支持亮 / 暗切换）
- **适合场景**：企业办公协同套件、跨端桌面 SaaS、AI Copilot 助手面板、生产力文档平台
- **不适合场景**：高饱和街头潮流站、重装饰插画风游戏社区、极度粗野主义实验网页
- **参考产品 / 网站**：Microsoft 365、Windows 11 设置、Microsoft Teams、Copilot Studio
- **Prompt 片段**：`Build a Microsoft Fluent 2 interface over a calm Mica backdrop (#f3f3f3 light / #202020 dark with subtle blue-lavender radial atmospheric tints) and elevated 8px cards with soft ambient shadows and 1px hairline strokes. Feature a centered bottom brand-blue (#0f6cbd / #479ef5 dark) tab indicator, soft 4px semantic badges, a brand-tinted message bar, and Fluent's signature 2px bottom-accented text input.`

### `shopify-polaris` · Shopify Polaris（Shopify Polaris）
- **视觉特征**：还原 Shopify 商家后台美学：#1a1a1a 深黑顶栏衬托 #f1f1f1 灰底画布与 12px 纯白描边卡片，信息密度与可读性俱佳。主按钮采用标志性 #303030 带顶部内高光与底部压边的 3D 微立体质感，配薄荷绿/浅蓝/暖黄圆点胶囊状态。（外观：仅浅色（原生））
- **适合场景**：电商商家后台、订单与库存管理系统、零售 SaaS、多门店经营分析台
- **不适合场景**：暗黑炫酷系开发工具、强艺术表达的作品集官网、高饱和娱乐直播平台
- **参考产品 / 网站**：Shopify Admin、Polaris Design System、Faire、Square Dashboard
- **Prompt 片段**：`Design a Shopify Polaris light-only merchant admin interface anchored by a #1a1a1a black top bar over a #f1f1f1 merchant canvas with 12px white cards (#e3e3e3 1px border and subtle bottom edge shadow). Include Polaris pastel pill status badges with inner dots (#cdfee1 green, #d5ebff info, #ffeb78 attention), an info banner, crisp 8px inputs, and Shopify's signature tactile 3D-beveled #303030 primary button.`

### `adobe-spectrum` · Adobe Spectrum（Adobe Spectrum）
- **视觉特征**：经典 Adobe Spectrum v1 专业创作工具风格，以冷静中性灰（#f5f5f5 / 暗色 #1e1e1e）与 4px 利落边框面板呈现高对比信息结构。采用实色语义状态块、4px 规整输入框，搭配 #0265dc 蓝胶囊主按钮与 2px 粗描边胶囊次按钮。（外观：支持亮 / 暗切换）
- **适合场景**：专业创意与多媒体工具、设计资产管理、企业级内容生产与审核工作台
- **不适合场景**：轻快圆润的社交娱乐产品、强温暖手工艺感的生活品牌站、儿童教育应用
- **参考产品 / 网站**：Adobe Creative Cloud Web、Adobe Experience Cloud、Adobe Fonts、Behance 后台
- **Prompt 片段**：`Craft a utilitarian Adobe Spectrum v1 creative-tool interface on a neutral cool-grey canvas (#f5f5f5 light / #1e1e1e dark) with crisp 4px-radius bordered panels, high-contrast typography, and an Adobe-red geometric mark. Use solid saturated 4px semantic status badges (green #12805c, blue #0265dc, orange #cb6f10), 4px inputs, and pill-shaped 999px controls pairing a #0265dc (#378ef0 dark) CTA with a bold 2px-outlined secondary pill.`

### `adobe-spectrum-2` · Adobe Spectrum 2（Spectrum 2）
- **视觉特征**：新一代 Adobe Spectrum 2 全面转向温和且富有表现力的视觉语言：16px 大圆角悬浮白卡配轻柔扩散投影，改用更亲和的几何无衬线字体。主色调升级为明快 #3b63fb 钴蓝紫，搭配高呼吸感 999px 胶囊控件与清透粉彩状态标签。（外观：支持亮 / 暗切换）
- **适合场景**：新一代 AI 创意平台、跨端协同设计工具、现代企业内容工作台、友好型创作者产品
- **不适合场景**：追求传统硬朗直角工业风的系统、纯黑白极客命令行控制台、重复古印刷风页面
- **参考产品 / 网站**：Adobe Firefly、Adobe Express、Spectrum 2 Preview、GenStudio
- **Prompt 片段**：`Design an expressive Adobe Spectrum 2 interface using friendly geometric sans typography over a warm-neutral canvas (#f8f8f8 light / #181818 dark) with generously rounded 16px floating cards and soft diffused shadows. Accent the experience with vibrant cobalt-indigo (#3b63fb / #5c7eff dark), soft lavender-tinted KPI and callout surfaces, vibrant pastel rounded-full status chips, 10px inputs, and generously padded 999px pill buttons.`

---

## 数据与工具看板（10 种）

> 面向监控、经营、分析与业务复盘的看板范式，突出数据层级与可视化特征。

### `data-dense-dashboard` · 高密度数据看板（Data-Dense Dashboard）
- **视觉特征**：浅灰白或深炭黑面板配 1px 锐利细边框、2px 极小圆角和斑马纹数据行，深石板顶栏与高饱和蓝色主操作清晰分区；IBM Plex 与等宽数字（tabular-nums）配合内嵌多柱直方图，静默无多余动效。（外观：支持亮 / 暗切换）
- **适合场景**：BI 运维大屏、量化交易终端、日志/指标密集型后台、多维度报表工作台
- **不适合场景**：面向普通消费者的营销落地页、强情绪表达的品牌官网、移动端单手轻阅读页
- **参考产品 / 网站**：Bloomberg Terminal、Grafana、Datadog Metrics、ClickHouse Cloud
- **Prompt 片段**：`Design a Data-Dense Dashboard interface inspired by Bloomberg and Grafana with maximum information visibility. Use a compact 32px dark-slate utility top bar, crisp 1px grid cell borders, 2px sharp radii, zebra-striped tabular rows, IBM Plex Sans paired with tabular monospace numbers, and embedded mini multi-bar histograms on light slate (#e9eef4/#ffffff) or deep charcoal (#080c13/#0f1623) surfaces.`

### `executive-dashboard` · 管理层摘要看板（Executive Dashboard）
- **视觉特征**：以素净石板象牙白（暗色为深藏青）为画布，搭配柔和投影的焦点指标卡、10px 优雅圆角与细发丝分割线；几何无衬线字体放大核心指标至 44px，辅以祖母绿上升趋势曲线，克制克简、几无动效干扰。（外观：支持亮 / 暗切换）
- **适合场景**：高管周报/月报摘要、CEO 经营驾驶舱、董事会汇报大屏、OKR 核心指标总览
- **不适合场景**：需要高频筛选和逐行编辑的明细后台、工程师排障终端、信息极度密集的监控面板
- **参考产品 / 网站**：Stripe Sigma Executive View、Linear Insights、Causal、Carta Boardroom
- **Prompt 片段**：`Create an Executive Dashboard designed for C-suite boardroom clarity with generous whitespace and minimal visual noise. Use a calm slate-ivory (#f8fafc) or deep navy (#0b1120) canvas, elevated white/navy summary cards with subtle borders and soft shadows, Plus Jakarta Sans geometry, a commanding 44px focal KPI paired with a clean emerald upward Bezier trend curve, and muted slate-navy primary actions.`

### `real-time-monitoring` · 实时监控看板（Real-Time Monitoring）
- **视觉特征**：全暗夜深蓝黑（#070b12）叠加微细遥测网格与高对比冷白等宽字，3px 锐利圆角卡片左侧嵌入翡翠绿/青色/琥珀黄状态条；顶部呼吸脉冲 LIVE 指示灯与青绿荧光示波器折线图共同强化实时流式感。（外观：仅深色（原生））
- **适合场景**：SRE 监控中心、NOC 网络运维大屏、实时风控告警台、IoT 遥测流监控系统
- **不适合场景**：需要打印或强日光下阅读的文档系统、温和舒缓的医疗/教育前台、日常浅色办公表单
- **参考产品 / 网站**：Datadog Live Tail、Grafana Alerting、New Relic One、Cloudflare Radar
- **Prompt 片段**：`Build a dark-only Real-Time Monitoring NOC cockpit on a deep obsidian telemetry grid (#070b12) with dark slate panels (#0c1422) and crisp 1px borders (#1d2e47). Include a pulsing emerald LIVE status LED badge, a glowing emerald-cyan oscilloscope waveform chart, tabular JetBrains Mono timestamps, and 3px left status-accent bars in emerald, cyan, and amber for high-contrast stream scanning.`

### `drill-down-analytics` · 下钻分析看板（Drill-Down Analytics）
- **视觉特征**：冷灰底配纯白子卡片与浅蓝高亮父节点卡，6px 规整圆角与清晰 1px 描边；顶部用 › 连接符呈现层级面包屑，下方以 2px 蓝色树形竖线和水平分支短横直观串联父汇总与子级条目，无冗余装饰动画。（外观：支持亮 / 暗切换）
- **适合场景**：多维 OLAP 下钻报表、组织架构与预算分解页、目录式项目进度追踪、根因排查树
- **不适合场景**：平铺并列无层级的瀑布流卡片、单层简单仪表盘、强调视觉冲击的品牌宣传页
- **参考产品 / 网站**：Tableau Drill-Down、Apache Superset、Metabase、Asana Portfolio Tree
- **Prompt 片段**：`Design a Drill-Down Analytics explorer that makes hierarchical summary-to-detail relationships unmistakable. Style the header navigation as a chevron-connected breadcrumb trail, highlight the parent summary card with a left cobalt accent bar and disclosure caret, and indent child items beneath it with a 2px vertical tree line and horizontal branch ticks on crisp white (#ffffff) or deep navy (#121b2e) surfaces.`

### `comparative-analytics` · 对比分析看板（Comparative Analysis Dashboard）
- **视觉特征**：以钴蓝代表本期、石板灰代表基线形成清晰双色体系，8px 圆角卡片配顶部色条；头部用水平双条进度图直观拉出 86% 对 74% 的差值与绿色增幅标签，主体采用双列对称网格方便左右横向扫视。（外观：支持亮 / 暗切换）
- **适合场景**：A/B 实验结果看板、同比/环比经营对比、区域或渠道业绩对标、多版本性能基准测试
- **不适合场景**：纯单维度流水列表、线性时间轴日志、需要超宽表格列展示的财务明细账
- **参考产品 / 网站**：Statsig、Optimizely Experimentation、Google Analytics Compare、PostHog Experiments
- **Prompt 片段**：`Create a Comparative Analysis Dashboard built for A/B and period-over-period benchmarking. Pair vivid cobalt blue (#2563eb) for current metrics against cool slate (#64748b) for baseline values, render a dual-bar comparison meter with a green delta pill (+12%) in the split header, and organize items in a balanced two-column card grid with top accent strips and inline delta readouts.`

### `heat-map-dashboard` · 热力图看板（Heat Map & Heatmap Style）
- **视觉特征**：以清淡松灰底或暗森黑为基调，通过 7×3 圆角矩阵色块将翡翠绿、青绿、琥珀与灰蓝映射为强度梯度；列表行依据状态呈现深绿/暖琥珀/冷灰底色与 5px 左侧热力色条，底部辅以连续色标横条说明刻度。（外观：支持亮 / 暗切换）
- **适合场景**：活跃度与贡献日历、相关性矩阵分析、时段流量峰谷分布、集群节点负载热区图
- **不适合场景**：需要精确到小数点后多位的会计凭证、色弱无辅助标注的合规报表、纯文字长文阅读
- **参考产品 / 网站**：GitHub Contributions、Datadog Host Map、Hotjar Heatmaps、Grafana Heatmap Panel
- **Prompt 片段**：`Design a Heat Map Dashboard centered on color-coded intensity encoding. Feature a crisp 7x3 rounded thermal matrix grid cycling emerald (#059669), teal (#14b8a6), amber (#f59e0b), and cool slate cells, pair it with intensity-tinted list rows accented by 5px thermal left bars, and include a continuous horizontal gradient legend strip using IBM Plex and tabular monospace metrics.`

### `predictive-analytics` · 预测分析看板（Predictive Analytics）
- **视觉特征**：冰靛白（#f5f7ff）或深空靛蓝（#0c0f1d）底色搭配靛蓝与紫罗兰渐变强调色、10px 现代圆角与轻盈细边框；核心图表由实线历史值穿过基准虚线平滑过渡至虚线预测曲线，外裹半透明紫色置信带并点缀星芒 AI 提示。（外观：支持亮 / 暗切换）
- **适合场景**：AI 销量与营收预测、容量规划与趋势推演、异常检测与风险预警、场景模拟分析平台
- **不适合场景**：仅展示静态历史流水账的传统 ERP、复古拟物风或极度保守的政务公文界面
- **参考产品 / 网站**：Palantir Foundry、Databricks Lakehouse AI、Anaplan Forecast、Snowflake Cortex
- **Prompt 片段**：`Build a Predictive Analytics dashboard with an analytical indigo-violet aesthetic (#f5f7ff light / #0c0f1d dark). Showcase an inline forecast chart where a solid indigo actual line crosses a vertical now-marker into a dashed violet prediction curve wrapped in a translucent shaded confidence-interval fan, accented with subtle sparkle AI labels, clean 10px rounded cards, and an indigo-to-violet gradient primary CTA.`

### `user-behavior-analytics` · 用户行为分析看板（User Behavior Analytics）
- **视觉特征**：纯净灰白或深石板底面搭配高辨识度产品紫（#7c3aed）与青绿（#14b8a6），8–10px 轻快圆角与胶囊标签；头部内嵌 100%→86%→64% 三阶横向漏斗条，列表行叠加对应宽度的柔色进度底纹模拟用户旅程转化。（外观：支持亮 / 暗切换）
- **适合场景**：增长黑客与转化漏斗分析、用户留存与分群（Cohort）洞察、产品埋点事件看板、增长实验复盘
- **不适合场景**：传统银行柜面与严谨财务审计系统、工业重型 SCADA 控制台、纯文本百科文档
- **参考产品 / 网站**：Mixpanel、Amplitude、PostHog Product Analytics、GrowingIO
- **Prompt 片段**：`Create a User Behavior Analytics dashboard in the spirit of Mixpanel and Amplitude. Combine crisp white (#ffffff) or deep slate (#0d111a) surfaces with vibrant product purple (#7c3aed) and teal (#14b8a6), render a 3-stage stepped horizontal conversion funnel (100% -> 86% -> 64%) in the KPI header, and give journey rows subtle progressive horizontal fill bars with pill status badges.`

### `financial-dashboard` · 财务看板（Financial Dashboard）
- **视觉特征**：暖雪花石膏白（#fafaf8）或深松黑（#0b1210）纸感底面，顶部深森绿（#065f46）压线与古铜金（#b45309）点缀，2px 克制方角；衬线标题混排等宽财务数字，头部下方设经典双线会计分割线（double rule）与条纹总账行。（外观：支持亮 / 暗切换）
- **适合场景**：企业财务营收与现金流看板、投研资产组合监控、预算与损益审计后台、机构级 Fintech 产品
- **不适合场景**：面向年轻社交娱乐的潮流社区、游戏化激励榜单、高饱和霓虹科技风展示页
- **参考产品 / 网站**：Mercury Treasury、Brex Empower、Stripe Billing、Bloomberg Wealth
- **Prompt 片段**：`Design a Financial Dashboard with institutional Wall Street ledger precision. Pair warm alabaster (#fafaf8) or deep pine (#0b1210) surfaces with forest emerald (#065f46) and muted antique gold (#b45309) accents, combine serif headings with tabular monospace accounting figures, add a crisp double-line accounting rule beneath the header, and format rows as clean pinstriped ledger entries with sharp 2px radii.`

### `sales-intelligence` · 销售看板（Sales Intelligence Dashboard）
- **视觉特征**：清爽浅蓝灰或深海蓝底搭配高能量珊瑚橙（#ea580c）与皇家蓝（#1d4ed8），7–9px 现代圆角与清晰卡片层级；头部内嵌 S1–S4 四段互锁箭头管线进度条，每条商机行均配纵向色标条与销售负责人胶囊徽章。（外观：支持亮 / 暗切换）
- **适合场景**：CRM 商机管线追踪、销售团队配额与业绩榜单、区域赢单率复盘、B2B 营收预测工作台
- **不适合场景**：极简安静的阅读笔记工具、低饱和医疗科研仪器界面、需要高度肃穆感的法务审计系统
- **参考产品 / 网站**：Salesforce Sales Cloud、HubSpot CRM、Gong Revenue Intelligence、Pipedrive
- **Prompt 片段**：`Build a modern Sales Intelligence CRM revenue deck inspired by Salesforce and HubSpot. Use energetic coral-orange (#ea580c) and royal blue (#1d4ed8) accents on crisp light slate-blue (#f5f7fc) or deep navy (#0b101c) surfaces, display a 4-stage interlocking chevron pipeline progress bar in the KPI header, and style deal rows like a dynamic leaderboard with vertical stage indicators and rounded owner pills.`

---

## 内容、排版与极简（14 种）

> 以排版、留白、网格秩序、可读性与自然材质为主导的克制风格。

### `minimalism-swiss` · 极简 / 瑞士风（Minimalism & Swiss Style）
- **视觉特征**：以纯白与深炭双色画布搭配 Helvetica 风格无衬线体，0–2px 锐利边角、1px 全宽水平细线与克制的瑞士红（#e11d48）圆点与导航下划线构建清晰层级，零多余装饰。（外观：支持亮 / 暗切换）
- **适合场景**：SaaS 工作台、开发者文档、效率工具、作品集、企业官网与高频阅读型 Web 应用
- **不适合场景**：强游戏化娱乐产品、节日大促营销页、需要浓烈情感氛围的潮牌活动页
- **参考产品 / 网站**：Linear、Notion、Vercel 文档、Dieter Rams / Braun 工业设计
- **Prompt 片段**：`Design a timeless Minimalism & Swiss Style interface with a crisp #ffffff (dark: #0f0f0f) canvas, Helvetica-inspired grotesque typography, generous negative space, razor-thin 1px full-bleed horizontal rules, 0–2px corners, and a single disciplined Swiss crimson (#e11d48) accent dot and active underline.`

### `swiss-modernism-2` · 瑞士现代主义 2.0（Swiss Modernism 2.0）
- **视觉特征**：在暖瑞士档案纸底（#f5f4ef）上铺陈 12 列建筑细网格线与 4px 纯黑顶栏，采用不对称双栏头部、2px 黑色结构线框与 50px 克莱因蓝（#002fa7）超大数字，搭配亮红（#ff2400）增量与零圆角表格。（外观：仅浅色（原生））
- **适合场景**：设计机构官网、建筑与艺术展览站、数据年报、创意科技品牌发布页
- **不适合场景**：温情生活服务类应用、儿童教育产品、追求柔和亲和力的 C 端消费 App
- **参考产品 / 网站**：Josef Müller-Brockmann 海报体系、Pentagram、瑞士国家设计奖官网
- **Prompt 片段**：`Build a Swiss Modernism 2.0 poster-meets-web layout on warm archival off-white (#f5f4ef) with visible faint 12-column architectural grid lines, a bold black top rule, 2px black structural dividers, asymmetric two-column header featuring oversized 50px International Klein Blue (#002fa7) grotesque numerals, vivid Swiss red (#ff2400) accents, and zero-radius modular cells.`

### `editorial-magazine` · 编辑 / 杂志网格（Editorial Grid / Magazine）
- **视觉特征**：暖象牙纸面（#faf7f2）结合双细线经典刊头、高对比衬线标题与酒红（#7c2d12）点缀；正文采用左栏目录式列表配右栏斜体引文的两栏杂志分栏，带装饰性超大斜体开引号与点状分隔线。（外观：仅浅色（原生））
- **适合场景**：深度媒体与专栏、品牌画报、精品电商故事页、数字期刊、文化播客与周刊
- **不适合场景**：高密度实时交易终端、重交互表格后台、需要紧凑同屏操作的多面板工具
- **参考产品 / 网站**：The New Yorker、Kinfolk、Monocle、Stripe Press
- **Prompt 片段**：`Create an Editorial Grid / Magazine spread on warm ivory paper (#faf7f2) featuring a classic double-hairline masthead, high-contrast Playfair/Noto Serif display typography, deep burgundy (#7c2d12) editorial accents, dotted agenda dividers, and an asymmetric two-column body pairing the list with a dedicated pull-quote column crowned by an oversized italic opening quote.`

### `e-ink-paper` · 墨水屏 / 纸感（E-Ink / Paper）
- **视觉特征**：暖米灰哑光纸基（#f1efe8）叠加极细 SVG 纸张颗粒，全程 100% 纯墨黑灰单色（零任何彩色饱和度）、零阴影，仅凭 1px 墨水实线与虚线、反白墨块标签及古典衬线字体营造纸质阅读静谧感。（外观：仅浅色（原生））
- **适合场景**：电子阅读器、长文写作与笔记应用、专注番茄钟、极简 RSS 阅读器、慢科技工具
- **不适合场景**：多状态彩色监控大屏、电商促销页、强视觉刺激的社交娱乐与短视频应用
- **参考产品 / 网站**：reMarkable 平板 UI、Kindle 电子书、Daylight Computer、iA Writer
- **Prompt 片段**：`Craft an E-Ink / Paper interface on a warm matte #f1efe8 paper surface with subtle fine-grain SVG noise, strictly 100% monochrome ink tones (#1c1b18 and #5a5852 with zero saturated colors), zero box shadows, crisp 1px solid and dashed ink rules, classic editorial serif typography, and calm slow-tech reading stillness.`

### `exaggerated-minimalism` · 夸张极简（Exaggerated Minimalism）
- **视觉特征**：纯白与纯黑（支持深色完全反色）极致对比，顶部 10px 宽字距微型导航与 25px 紧字距粗标题、56px 极粗黑体数字形成剧烈尺幅反差，辅以 2px 粗黑结构线与圆润全黑胶囊按钮。（外观：支持亮 / 暗切换）
- **适合场景**：先锋品牌首屏、设计师个人作品集、独立工作室、潮流发布会与概念展示页
- **不适合场景**：复杂多层级企业 ERP、表单密集型审批系统、需要温和中性信息密度的阅读器
- **参考产品 / 网站**：Balenciaga 官网、Nothing 品牌站、A24、Framer 先锋模板
- **Prompt 片段**：`Design an Exaggerated Minimalism statement UI with stark pure #ffffff/#000000 inversion (and dark mode inverse), extreme typographic scale contrast between tiny tracked-out 10px navigation and monumental 56px black-weight numerals with tight -0.05em tracking, bold 2px structural borders, generous negative space, and chunky solid pill CTAs.`

### `flat-design` · 扁平化（Flat Design）
- **视觉特征**：严格遵循纯二维扁平原则，彻底去除阴影与渐变；采用鲜明扁平天蓝（#2563eb）通栏导航、实心扁平青绿（#0d9488）指标块及翠绿/琥珀/珊瑚实心矩形状态标签，配合几何无衬线字体清晰分区。（外观：仅浅色（原生））
- **适合场景**：轻量协作看板、校园与政务信息门户、入门级工具产品、信息图与轻量后台
- **不适合场景**：高端奢侈品官网、追求拟物光影质感的创意工具、沉浸式 3D 体验站
- **参考产品 / 网站**：Windows Metro UI、早期 Google Material 扁平体系、Trello 经典看板
- **Prompt 片段**：`Build a classic 2D Flat Design interface with zero shadows and zero gradients, bold color-blocked surfaces including a solid vivid sky-blue (#2563eb) header bar with white text, a flat teal (#0d9488) KPI tile, crisp white flat rows, solid-filled emerald/amber/coral rectangular status badges, 4px corners, and clean geometric sans-serif typography.`

### `bento-box-grid` · 便当盒网格（Bento Box Grid）
- **视觉特征**：在柔和冷灰（深色为深锌黑 #09090b）底布上以 1.42fr:1fr 非对称 CSS Grid 划分 14px 圆角独立模块，标题、深色/靛蓝撞色 KPI 瓷砖、任务卡、淡紫引文卡与底部操作条各自成格、留白均衡。（外观：支持亮 / 暗切换）
- **适合场景**：现代产品功能总览页、AI 与 SaaS 仪表盘、个人主页、年度总结与发布页
- **不适合场景**：超长线性文章排版、需要跨页连续打印的传统表单或公文系统
- **参考产品 / 网站**：Linear 功能页、Bento.me、Raycast 官网、Vercel AI 产品页
- **Prompt 片段**：`Create a modern Bento Box Grid layout on a soft #f2f2f5 (dark: #09090b) backdrop using an asymmetric CSS Grid (1.42fr 1fr) of distinct 14px-rounded modular tiles with subtle 1px borders, pairing a clean title tile, a bold charcoal/indigo accent KPI tile, a structured list card, a softly tinted quote tile, and a full-width rounded action bar.`

### `bento-grids-legacy` · 便当盒网格（旧版）（Bento Grids (Legacy)）
- **视觉特征**：承袭 2022–2023 苹果发布会经典范式：纯白画布上排布无边框浅灰（#f5f5f7）18px 大圆角对称卡片，核心指标采用蓝紫粉渐变文字（#0071e3→#9b51e0），搭配 2×2 对称任务磁贴与全胶囊按钮。（外观：仅浅色（原生））
- **适合场景**：消费电子硬件参数页、App 功能亮点展示、新品发布会专题与轻量概览页
- **不适合场景**：高密度专业 B 端后台、暗黑极客风开发工具、需要强边界分割的金融表格
- **参考产品 / 网站**：Apple iPhone 14/15 发布会总结页、macOS 特性概览页
- **Prompt 片段**：`Design a 2022–2023 Apple Keynote Bento Grids (Legacy) layout on a pure #ffffff canvas with borderless soft light-grey (#f5f5f7) 18px-rounded symmetrical tiles, large Apple blue-to-purple gradient-text KPI numbers (#0071e3 to #9b51e0), a clean 2x2 modular card grid for tasks, pastel pill badges, and airy consumer-grade pill CTAs.`

### `accessible-ethical` · 无障碍优先（Accessible & Ethical）
- **视觉特征**：以纯黑白 21:1 最高对比度（深色模式同样严格反转）配合 13px+ 易读大字号，输入框与主按钮配备 2px 高可见度焦点环（蓝/黄），状态徽章强制叠加 ✓/●/▲ 形状符号与粗边框，绝不单靠颜色传递信息。（外观：支持亮 / 暗切换）
- **适合场景**：公共服务与政务平台、医疗健康、金融账务、教育考试及面向全人群的通用产品
- **不适合场景**：刻意追求低对比朦胧氛围或纯艺术实验性的先锋视觉展示页
- **参考产品 / 网站**：GOV.UK Design System、BBC GEL、USWDS 美国联邦设计系统
- **Prompt 片段**：`Build a WCAG AAA Accessible & Ethical interface using pure #ffffff/#000000 (>10:1 contrast, with pure dark inversion), larger 13–14px readable body typography, unmistakable 2px high-visibility focus rings (#005fcc light / #ffd43b dark), underlined active navigation, and high-contrast bordered status badges paired with explicit ✓/●/▲ symbols so color is never the sole cue.`

### `inclusive-design` · 包容性设计（Inclusive Design）
- **视觉特征**：采用防视觉疲劳的低眩光暖米底（#fbfaf6，深色为柔和炭蓝 #13161b）与宽松字距行高，全程使用色觉无障碍 Okabe-Ito 蓝/橙/蓝绿调色盘，状态标签绑定圆/菱/方不同几何图形，按钮确保 36px 宽大触控热区。（外观：支持亮 / 暗切换）
- **适合场景**：大众出行与民生服务、多龄段通用软件、医疗问诊、全球化协作与教育平台
- **不适合场景**：依赖红绿涨跌色编码的传统股市终端、极度压缩空间的紧凑微件
- **参考产品 / 网站**：Microsoft Inclusive Design、Shopify Polaris 无障碍指南、NHS Digital
- **Prompt 片段**：`Design an Inclusive Design UI with a low-glare warm cream (#fbfaf6, dark: #13161b) surface, generous letter-spacing and line-height for dyslexia comfort, a color-blind-safe Okabe-Ito palette (#0072b2 blue, #009e73 bluish-green, #e69f00 orange—zero red/green ambiguity), distinct circle/diamond/square geometric markers beside status labels, and chunky 36px touch-friendly buttons.`

### `dark-mode-oled` · 纯黑暗色模式（Dark Mode (OLED)）
- **视觉特征**：严格纯黑（#000000）OLED 零背光画布搭配 #07090e 极微层级容器与 1px 暗灰（#1f2937）发丝边框，纯白主文字配合高辨识度的电光天蓝（#38bdf8）与薄荷绿（#34d399）发光高亮，夜间锐利护眼。（外观：仅深色（原生））
- **适合场景**：夜间模式移动端 App、影音播放、车载与穿戴设备、开发者监控面板、暗黑阅读器
- **不适合场景**：主打阳光清新调性的母婴/鲜花电商、强纸质印刷感的长文出版站点
- **参考产品 / 网站**：X (Twitter) Lights Out 模式、Apple Watch OLED UI、Spotify / Vercel 暗黑版
- **Prompt 片段**：`Create a true pitch-black Dark Mode (OLED) interface on a pure #000000 power-saving canvas with zero grey wash, razor-thin 1px #1f2937 hairline borders around subtle #07090e containers, crisp pure white (#ffffff) primary text, and luminous electric sky (#38bdf8) and mint (#34d399) accents that pop cleanly against pure OLED black.`

### `organic-biophilic` · 自然有机（Organic Biophilic）
- **视觉特征**：以淡鼠尾草奶油底（#f3f7f2）与右上角植物叶片 SVG 剪影营造自然呼吸感，卡片采用不规则有机圆角（18px 26px 20px 24px），森林深绿（#1b4332）衬线标题搭配苔藓与桉树淡绿胶囊标签，温和舒缓。（外观：仅浅色（原生））
- **适合场景**：冥想与身心健康、有机食品、可持续环保品牌、园艺社区、生态旅游产品
- **不适合场景**：硬核赛博电竞、高频量化交易终端、重工业机械控制系统
- **参考产品 / 网站**：Headspace 自然主题、Allbirds 环保官网、Calm 冥想应用
- **Prompt 片段**：`Craft an Organic Biophilic wellness interface on a soft sage-cream (#f3f7f2) canvas with a delicate botanical leaf SVG silhouette in the background, asymmetric organic rounded corners (18px 26px 20px 24px), deep forest green (#1b4332) serif headlines paired with clean sans-serif body text, and eucalyptus (#d8f3dc) pill accents.`

### `biomimetic-organic-2` · 仿生有机 2.0（Biomimetic / Organic 2.0）
- **视觉特征**：在珍珠薄荷底色（#eef8f6）上叠加柔焦细胞气泡径向光晕与细微细胞网纹，半透明膜质感容器（22px 圆角与内高光）搭配生物荧光青（#0891b2）至藻青绿（#65a30d）流动渐变与胶囊交互，富有未来生命感。（外观：仅浅色（原生））
- **适合场景**：生物科技与合成生物、AI 生命科学、未来健康穿戴、生成式艺术与前沿科研产品
- **不适合场景**：传统复古手作电商、严肃法律政务文档、极简纯黑白工具
- **参考产品 / 网站**：DeepMind AlphaFold 视觉、Humane / 生物科技实验室官网、生成式流体视觉展
- **Prompt 片段**：`Design a Biomimetic / Organic 2.0 generative cellular UI on a luminous pearl-mint (#eef8f6) canvas layered with soft translucent bubble radial orbs and fine cellular SVG geometry, translucent membrane cards (rgba(255,255,255,0.78), 22px radius, crisp inner specular highlight), and bioluminescent teal (#0891b2) to algae-lime (#65a30d) gradients.`

### `nature-distilled` · 自然提炼（Nature Distilled）
- **视觉特征**：模拟细亚麻编织纹理的原色暖沙底（#efe7db）搭配未漂白暖纸卡片（#f8f3ec）与 1px 麦秆边框，浓萃咖啡木色（#2c211b）衬线排版佐以温润赤陶红棕（#9a4e32）点缀，克制圆角尽显 Aesop 式匠心质感。（外观：仅浅色（原生））
- **适合场景**：香氛护肤与精品茶咖、手作陶瓷与家居品牌、精品民宿、独立生活方式刊物
- **不适合场景**：霓虹夜店活动、科幻游戏界面、追求科技冷峻感的云基础设施控制台
- **参考产品 / 网站**：Aesop 伊索官网、Muji 实验室、Cereal 杂志、Kinfolk 家居商店
- **Prompt 片段**：`Build a Nature Distilled Wabi-Sabi / Aesop-inspired interface on a raw linen-sand (#efe7db) textured canvas with unbleached warm paper (#f8f3ec) surfaces, delicate 1px #d9cbb8 borders, espresso timber (#2c211b) editorial serif typography, warm clay terracotta (#9a4e32) accents, and restrained 4–5px craft corners.`

---

## 品牌与营销落地页（8 种）

> 强调首屏冲击、转化路径、社会背书与产品叙事的营销页面结构。

### `hero-centric` · 大首屏落地页（Hero-Centric Design）
- **视觉特征**：深海黑曜石底色（#070a14）叠加顶部靛蓝至青色径向聚光灯与点阵背景，半透明毛玻璃导航栏配渐变发光标题与高亮核心指标卡片，主按钮采用高对比度靛青渐变外发光。（外观：仅深色（原生））
- **适合场景**：旗舰 SaaS 新品发布页、AI 工具官网首屏、开发者平台主落地页与品牌重塑宣传页
- **不适合场景**：复杂后台多维表格、高频文书录入系统或需要大面积白底打印的文档页面
- **参考产品 / 网站**：Linear、Vercel、Raycast、Resend
- **Prompt 片段**：`Design a Hero-Centric dark SaaS landing page on an obsidian-navy (#070a14) canvas illuminated by a top radial indigo-to-cyan spotlight glow and subtle dot grid. Pair a translucent glassmorphism navbar with an oversized gradient display headline, a glowing centerpiece metric card, and a luminous indigo-to-cyan gradient primary CTA button.`

### `conversion-optimized` · 转化导向落地页（Conversion-Optimized）
- **视觉特征**：纯净白底搭配顶部暖琥珀价值提醒条，清单采用翠绿勾选图标引导视线直下，底部转化为暖黄绿渐变描边的高亮行动框并附带底部安心背书文案与高对比橙色主 CTA。（外观：仅浅色（原生））
- **适合场景**：广告投放着陆页、免费试用注册页、课程/活动报名页与线索收集漏斗页面
- **不适合场景**：需要深度自由浏览的内容社区、百科知识库或高度艺术化的品牌画册
- **参考产品 / 网站**：Unbounce、HubSpot 着陆页、Stripe Checkout、Superhuman
- **Prompt 片段**：`Design a Conversion-Optimized light landing page on a crisp #ffffff canvas with a warm amber top urgency banner, uncluttered emerald checkmark benefit rows, and a prominent highlighted bottom conversion box featuring a tinted amber-emerald border, a bold high-contrast orange (#ea580c) primary CTA, and a subtle trust-assurance checkmark footer.`

### `feature-rich-showcase` · 功能陈列落地页（Feature-Rich Showcase）
- **视觉特征**：亮色采用清透灰白底（#f8fafc）配纯白卡片，暗色切换为深石板蓝（#0f172a）配立体卡片；核心列表以 2×2 网格呈现四枚带彩色几何图标徽章的价值卡片，皇家靛蓝（#4f46e5）贯穿导航与主操作。（外观：支持亮 / 暗切换）
- **适合场景**：多模块 B2B SaaS 产品介绍页、效率套件功能总览页与版本更新能力清单页
- **不适合场景**：单一卖点快消品单页或追求极度留白与情绪化叙事的独立品牌页
- **参考产品 / 网站**：Figma、Notion、Framer、Atlassian
- **Prompt 片段**：`Design a Feature-Rich Showcase SaaS landing page supporting light (#f8fafc canvas, #ffffff cards) and dark (#0f172a canvas, #1e293b cards) modes with a royal indigo (#4f46e5) brand palette. Organize core capabilities into a crisp 2x2 grid of elevated benefit cards topped with color-coded geometric icon badges, paired with a structured top metric callout and product-showcase polish.`

### `minimal-direct` · 极简直给落地页（Minimal & Direct）
- **视觉特征**：通体纯白背景（#ffffff）约束在 440px 居中窄栏，彻底去除阴影、渐变与卡片底色，仅以精炼黑墨（#111）排版、极细发丝分隔线、微型状态圆点与唯一实心黑色胶囊主按钮建立清晰节奏。（外观：仅浅色（原生））
- **适合场景**：极简效率工具官网、独立开发者产品页、开源项目主页与高频阅读型更新说明页
- **不适合场景**：需要强视觉冲击的游戏宣发页、重运营促销会场或高密度多栏仪表盘
- **参考产品 / 网站**：Things 3、Basecamp、iA Writer、Apple 极简专题页
- **Prompt 片段**：`Design a Minimal & Direct landing page on a pure #ffffff canvas constrained to a generous centered single column (max-width 440px) with zero background cards, gradients, or heavy borders. Rely on crisp #111 typography, hairline #f0f0f0 dividers, subtle status dots, and a single solid black pill primary CTA for effortless reading speed.`

### `social-proof` · 口碑背书落地页（Social Proof-Focused）
- **视觉特征**：暖白底色（#fcfcfd）配合顶部评分信赖胶囊，将五星金色评分（★★★★★）与客户原声评价卡片通过视觉置顶突出为绝对主角并赋予淡蓝紫柔和阴影，下方衔接钴蓝（#2563eb）指标与带成员头像的成果记录。（外观：仅浅色（原生））
- **适合场景**：高客单价 B2B 获客页、口碑驱动型 SaaS 官网、咨询服务与教育培训转化页
- **不适合场景**：尚无用户背书的早期概念原型或偏重技术参数手册的底层 API 文档
- **参考产品 / 网站**：Loom、Testimonial.to、Calendly、G2 评价专题页
- **Prompt 片段**：`Design a Social Proof-Focused landing page on a warm #fcfcfd canvas with trustworthy cobalt (#2563eb) accents and a header rating badge. Visually elevate the customer testimonial card to the top centerpiece with golden ★★★★★ stars, verified attribution, and a soft blue-lavender shadow, followed by success metrics and avatar-badged contributor rows.`

### `interactive-product-demo` · 交互演示落地页（Interactive Product Demo）
- **视觉特征**：深暗舞台（#0b0e17）辅以紫蓝微光，正文完整嵌入带三色窗口圆点与虚拟地址栏的 macOS 浏览器模型中；关键指标角落附带紫蓝呼吸脉动热点环，任务项以等宽数字 01–04 步进引导高亮当前交互节点。（外观：仅深色（原生））
- **适合场景**：交互式产品导览页、无代码/设计工具试玩落地页与自助演示型 PLG 增长页面
- **不适合场景**：纯文字公告页、传统政企公文门户或低性能终端静态打印页面
- **参考产品 / 网站**：Arcade、Navattic、Storylane、Linear 交互演示
- **Prompt 片段**：`Design an Interactive Product Demo landing page on a dark #0b0e17 stage framing the product inside a sleek macOS browser window mockup with traffic-light dots and a monospace URL bar. Highlight the key metric with an animated purple-blue pulsing hotspot ring, number walkthrough rows 01–04 via monospace step badges, and accent the active step in luminous violet-blue.`

### `trust-authority` · 权威信任落地页（Trust & Authority）
- **视觉特征**：深沉权威的海军蓝（#0c2340）顶栏配金铜底边（#b45309）与绿色盾牌合规徽章，冷灰白正文区采用经典衬线标题搭配干练无衬线正文，小圆角白底台账表格、翠绿核验状态标签与海军蓝实心主按钮传递机构级公信力。（外观：仅浅色（原生））
- **适合场景**：金融科技与企业安全官网、合规审计平台、医疗政务系统及大客户采购说明页
- **不适合场景**：二次元潮玩品牌、年轻社交娱乐应用或追求夸张动效的创意实验站点
- **参考产品 / 网站**：Vanta、Okta、Stripe Enterprise、Bloomberg
- **Prompt 片段**：`Design a Trust & Authority enterprise landing page featuring an authoritative deep navy (#0c2340) header bar accented by a gold-bronze (#b45309) rule and a verified emerald shield badge. Pair formal serif headlines with crisp sans-serif copy on a cool #f8fafc surface, sharp 4px-radius ledger cards, emerald (#047857) verified tags, and a structured navy primary CTA.`

### `storytelling-driven` · 叙事型落地页（Storytelling-Driven）
- **视觉特征**：从奶白到暖杏（#fdf8f3 至 #f5ebe0）的柔和情绪渐变底色，搭配高表现力衬线主标题与章节眉标；任务列表左侧贯通 2px 赤陶橙（#c2410c）竖向叙事时间轴与圆形进度节点，辅以斜体引文与温润胶囊按钮。（外观：仅浅色（原生））
- **适合场景**：生活方式与消费品牌故事页、年度回顾/产品里程碑专题与独立设计工作室官网
- **不适合场景**：高频交易终端、严肃报错监控面板或追求极致冷峻科技感的硬核工具页
- **参考产品 / 网站**：Aesop、Airbnb Stories、Kinfolk、Patagonia 品牌专题
- **Prompt 片段**：`Design a Storytelling-Driven editorial landing page set on a warm cream-to-peach gradient (#fdf8f3 to #f5ebe0) with expressive serif headlines and burnt-sienna (#c2410c) emotional accents. Run a vertical 2px burnt-sienna narrative timeline rail with circular chapter nodes along the left of the list, paired with an italic pull-quote and warm pill-shaped CTAs.`

---

## 拟物、材质与空间（13 种）

> 通过光影、玻璃折射、软塑体积、物理质感与层叠纵深塑造立体界面。

### `neumorphism` · 新拟态（Neumorphism）
- **视觉特征**：以灰蓝单色（浅 #e6ebf1 / 深 #262a33）铺满画布并彻底取消硬边框，仅靠左上高光与右下暗影塑造浮凸卡片及深凹输入框与引用槽；配圆润几何无衬线字体与柔和蓝紫点缀。（外观：支持亮 / 暗切换）
- **适合场景**：智能家居控制面板、音频播放器、轻量效率小组件、软硬件配套 App
- **不适合场景**：高密度数据表格、强无障碍合规政务系统、需要极速扫描的多层级后台
- **参考产品 / 网站**：Apple Home 概念面板、Tesla 车载控温组件、Dribbble Soft UI 硬件控制页
- **Prompt 片段**：`Design a classic Neumorphism (Soft UI) interface on a uniform monochromatic surface (#e6ebf1 light / #262a33 dark) with zero hard borders. Sculpt all depth exclusively through dual opposing soft shadows (6px 6px 12px dark shadow, -6px -6px 12px light highlight) for extruded cards, buttons, and KPIs, paired with deeply debossed inset shadows for inputs, tracks, and callouts.`

### `soft-ui-evolution` · 柔和 UI 进化版（Soft UI Evolution）
- **视觉特征**：在暖灰白（#f4f6fa / 深 #141821）底面上抬升纯白卡片，以 1px 细高光边和多段柔和投影替代浑浊灰影，搭配高对比深墨字色与通透皇家蓝（#2563eb）主操作按钮。（外观：支持亮 / 暗切换）
- **适合场景**：现代 SaaS 工作台、团队协作工具、个人效率应用、注重无障碍体验的企业产品
- **不适合场景**：追求极端街头冲突感或重工业机甲氛围的潮流实验站点
- **参考产品 / 网站**：Things 3、Craft Docs、Cron Calendar、Stripe Dashboard 浅色模块
- **Prompt 片段**：`Build a Soft UI Evolution interface balancing gentle tactile warmth with crisp WCAG-ready contrast. Use a subtle cool-off-white canvas (#f4f6fa light / #141821 dark), elevated pure-white cards (#ffffff / #1d2331) with fine 1px highlight borders and clean multi-stop ambient shadows (avoid muddy grey neumorphic blobs), dark slate ink (#0f172a), and a vibrant royal blue (#2563eb) primary CTA.`

### `glassmorphism` · 玻璃拟态（Glassmorphism）
- **视觉特征**：以靛紫、洋红与青蓝发光球体构成深色背景，前景叠加 backdrop-filter 模糊半透明磨砂层、1px 半透明白边与顶部内高光，辅以高对比纯白文字和光泽胶囊标签。（外观：仅深色（原生））
- **适合场景**：金融卡包与 Web3 仪表盘、创意工作室落地页、音乐与媒体播放器、现代暗黑主题工具
- **不适合场景**：长篇深度阅读博客、低性能老旧设备端、需要极端克制印刷感的文档站
- **参考产品 / 网站**：macOS Big Sur 控制中心、Windows 11 Fluent Acrylic、Spline 创意展示页
- **Prompt 片段**：`Create a vibrant dark-mode Glassmorphism UI over a deep indigo-midnight backdrop (#130b36) illuminated by large glowing magenta (#ec4899), violet (#6366f1), and cyan (#06b6d4) radial orbs. Float translucent frosted panels using rgba(255,255,255,0.14), backdrop-filter blur(16px) saturate(140%), 1px rgba(255,255,255,0.28) borders, bright top inset sheen, and crisp pure-white typography.`

### `liquid-glass` · 液态玻璃（Apple）（Liquid Glass）
- **视觉特征**：采用深海翡翠、钴蓝与青碧流动焦散光带作底，界面以 22px 大圆角及全圆角悬浮胶囊呈现高饱和折射玻璃，边缘带亮白与冰蓝双色光学镜面内高光，视觉通透如水滴透镜。（外观：仅深色（原生））
- **适合场景**：旗舰级消费类 App、AI 随身助手界面、影音创作工具、系统级悬浮控制栏
- **不适合场景**：密集表单录入后台、弱 GPU 渲染环境、传统报刊式严肃资讯站点
- **参考产品 / 网站**：Apple iOS 26 / macOS Tahoe Liquid Glass、Apple Music 悬浮播放胶囊
- **Prompt 片段**：`Design an Apple-inspired Liquid Glass optical interface over a lush deep ocean-emerald-cobalt caustic backdrop (#041824 with flowing teal, aqua, and sapphire light bands). Render detached pill navigation and footer capsules plus 22px rounded optical cards using high-clarity glass gradients, backdrop-filter blur(22px) saturate(190%), and crisp chromatic rim highlights (white top specular inset + aqua bottom refraction).`

### `spatial-ui-visionos` · 空间界面（VisionOS）（Spatial UI (VisionOS)）
- **视觉特征**：模拟空间计算透视暗室柔和环境光，居中悬浮 26px 大圆角中性银灰玻璃主窗，上方分离出独立胶囊导航饰件，底部悬浮白色窗口抓手条，按钮采用凝视就绪的全圆角柔光胶囊。（外观：仅深色（原生））
- **适合场景**：XR / 空间计算应用、沉浸式媒体影院、3D 协作白板、未来感智能座舱界面
- **不适合场景**：传统密集 ERP 系统、印刷排版电子书、低分辨率小屏功能机界面
- **参考产品 / 网站**：Apple visionOS Safari & Photos、Disney+ Vision Pro 影院界面、JigSpace
- **Prompt 片段**：`Design an Apple VisionOS Spatial UI floating in a calm dim-room atmospheric gradient backdrop. Separate a centered compact top pill navigation ornament above a rounded 26px floating glass window in neutral frosted silver-grey (rgba(130,132,140,0.32), blur 30px, 1px specular white rim), pill-shaped gaze-ready buttons, and a subtle centered floating grabber bar beneath the window.`

### `claymorphism` · 黏土风（Claymorphism）
- **视觉特征**：以柔和薰衣草粉紫（#ece8ff）为底，搭配奶油白、薄荷绿、蜜桃粉、淡丁香等马卡龙色 20px 大圆角充气卡片，通过左上白光内影、右下彩暗内影及柔散投影呈现黏土立体感，配 Fredoka 圆体字。（外观：仅浅色（原生））
- **适合场景**：少儿教育与启蒙产品、休闲游戏与潮玩电商、轻松有趣的个人引导页与营销活动
- **不适合场景**：严肃金融机构、医疗临床系统、高频交易终端或重型 B2B 研发工具
- **参考产品 / 网站**：Duolingo 3D 活动页、Pitch 创意模板、Spline 粉彩 3D 交互站
- **Prompt 片段**：`Build a playful light-mode Claymorphism interface on a soft lavender-sky backdrop (#ece8ff) using friendly rounded typography (Fredoka). Craft chunky 18-22px inflated pastel clay cards in creamy white, mint (#d8f8e8), peach (#ffe4d6), lilac (#e6ddff), and butter yellow with iconic double-depth puffy shadows (bright top-left inner white highlight, colored bottom-right inner shade, and soft ambient drop shadow).`

### `tactile-deformable` · 可形变触感（Tactile Digital / Deformable UI）
- **视觉特征**：清爽银白棚拍底面上组合液态镀铬银顶栏、饱满硅胶质感数据胶囊与草莓粉果冻主按钮，按钮自带顶部弧形湿润高光条与果冻透底反光，整体呈现出仿佛一按即弹的软弹物理反馈。（外观：仅浅色（原生））
- **适合场景**：先锋消费电子品牌站、AI 创意玩具、交互式音频合成器、年轻化潮流社区
- **不适合场景**：政府公文门户、法律合规审计平台、极简黑白学术文献库
- **参考产品 / 网站**：Teenage Engineering 实验交互、Playdate 创意页、Apple Emoji 触感微交互
- **Prompt 片段**：`Create a Tactile Digital / Deformable UI on a bright silver-white studio backdrop (#eaf0f6). Combine brushed liquid-chrome metallic silver navigation and secondary buttons, plump glossy silicone-capsule KPI badges, and a hyper-glossy strawberry-pink jelly primary button (#ff7eb3 to #ff3d7f) complete with a curved top white specular reflection strip and soft rosy bounce glow.`

### `skeuomorphism` · 拟物化（Skeuomorphism）
- **视觉特征**：完整复刻经典实体工艺材质：顶部为带微拉丝纹理的阳极氧化铝栏与凹陷分段标签，主体铺暖调编织亚麻纹，列表如米白信纸，引用块为带虚线车缝线的复古皮革签，底部配凹槽输入框与经典 Aqua 晶莹蓝按钮。（外观：仅浅色（原生））
- **适合场景**：模拟硬件插件（DAW 合成器/效果器）、复古手账笔记、拟真仪器仪表与收藏类应用
- **不适合场景**：追求超轻量化跨端一致性的大型敏捷 SaaS 矩阵产品
- **参考产品 / 网站**：经典 iOS 6 备忘录与指南针、macOS Aqua 工具栏、Logic Pro 硬件模拟面板
- **Prompt 片段**：`Design a rich classic Skeuomorphism interface inspired by golden-era macOS Aqua and iOS 6 physical craftsmanship. Pair a horizontally brushed metallic silver top bar and recessed segmented tabs with a warm woven linen parchment background (#ebe5d8), ruled cream paper list card, recessed dark-glass mechanical KPI display, stitched-border tan leather callout, inset paper text input, and a bevelled glossy Aqua blue primary button.`

### `dimensional-layering` · 层叠纵深（Dimensional Layering）
- **视觉特征**：浅灰蓝点阵底板（深色下逐层提亮）之上将顶栏、列表卡、微叠压悬浮 KPI、右偏引用卡与顶层悬浮操作坞分置于五个清晰海拔平面，通过错位重叠与由浅入深的阶梯阴影构建明确空间秩序。（外观：支持亮 / 暗切换）
- **适合场景**：多任务项目看板、复杂信息架构仪表盘、现代设计工具与交互式报告界面
- **不适合场景**：极度扁平单栏纯文本阅读器、宽度极其受限的极简移动端卡片
- **参考产品 / 网站**：Google Material Elevation 架构示范、Linear 多层弹层、Figma 插件工作台
- **Prompt 片段**：`Craft a Dimensional Layering interface showcasing unmistakable architectural Z-axis depth in both light (#e2e8f2 base) and dark (#090d16 base, progressively lighter elevated planes) modes. Stack five distinct elevation tiers—dot-grid canvas, grounded nav, mid-level list sheet, overlapping high-elevation KPI card with deep ambient shadow (0 18px 34px -8px), offset callout, and floating top-tier action dock.`

### `hyperrealism-3d` · 3D 超写实（3D & Hyperrealism）
- **视觉特征**：以炭黑体积影棚光作舞台，置入带高光与暖琥珀边缘反光的写实金属球体，界面卡片采用深灰阳极氧化铝拉丝渐变、1px 机加工倒角高光与厚重落地暗影，搭配烫金渐变数字与立体斜角主按钮。（外观：仅深色（原生））
- **适合场景**：高端硬件旗舰发布页、超跑与奢侈品数字展厅、游戏外设及 3D 渲染引擎官网
- **不适合场景**：轻量公益资讯、追求极速白底打印友好度的办公文档与报表
- **参考产品 / 网站**：Apple Pro Display 官网、Nothing / Teenage Engineering 暗黑渲染页、Polestar 3D 展厅
- **Prompt 片段**：`Build a dark-studio 3D & Hyperrealism interface set on a volumetric charcoal stage (#0b0d12) accented with a realistic key-lit and rim-lit metallic 3D sphere. Sculpt matte anodized dark aluminum cards (#222733 to #0f1118) featuring crisp top-left machined specular bevels, heavy directional floor shadows, metallic gold gradient KPI typography, and a burnished 3D amber-gold bevelled CTA.`

### `product-preview-3d` · 3D 产品预览（3D Product Preview）
- **视觉特征**：模拟明亮建筑摄影无影棚径向打光与地面透视虚线轨道，KPI 卡片内嵌 360° 旋转轨道矢量图标，界面采用半透明洁白检测条与锐利黑墨（#111318）胶囊配置器控件，辅以等宽参数字体。（外观：仅浅色（原生））
- **适合场景**：工业设计 3D 选配器、汽车与家具 AR/360° 电商预览、硬件规格参数展示页
- **不适合场景**：强情绪叙事的复古插画博客、重娱乐社交信息流
- **参考产品 / 网站**：Polestar 汽车 3D 选配器、Apple AR Quick Look、Spline 产品交互展台
- **Prompt 片段**：`Design a bright 3D Product Preview configurator studio UI on a seamless architectural cyclorama backdrop (radial white #ffffff to cool studio grey #dde3ed) with a subtle perspective floor orbit ellipse. Overlay minimal translucent white HUD inspection cards, technical monospace telemetry, an inline 360-degree orbit reticle graphic inside the KPI widget, and crisp monochrome #111318 pill configurator controls.`

### `aurora-ui` · 极光渐变（Aurora UI）
- **视觉特征**：极夜深蓝（#060919）底色上叠加缓慢飘动的祖母绿、青色与紫罗兰有机极光光幕，前景采用深色半透明微光面板（rgba(10,16,34,0.62)）及青绿微发光描边，核心指标与主按钮自带流动极光渐变。（外观：仅深色（原生））
- **适合场景**：AI 生成式产品官网、开发者云平台、音乐与创意 SaaS、科技峰会与年度回顾页
- **不适合场景**：传统财务记账软件、户外强阳光下高频使用的现场作业端
- **参考产品 / 网站**：Raycast AI 页面、Vercel AI SDK、Linear 早期极光视觉、Arc 浏览器主题
- **Prompt 片段**：`Create a dark-mode Aurora UI set against a deep midnight arctic sky (#060919) washed with flowing organic emerald (#10b981), cyan (#06b6d4), and luminous violet (#8b5cf6) northern-lights curtains. Pair sleek dark translucent cards (rgba(10,16,34,0.62), subtle teal-tinted borders) with a glowing aurora-gradient KPI figure and matching iridescent primary CTA.`

### `gradient-mesh` · 网格渐变（Gradient Mesh / Aurora Evolved）
- **视觉特征**：以明亮日光系多点径向网格将蜜桃橙、玫瑰粉、天蓝、薄荷绿与奶油黄丝滑融合，前景承载高通透白瓷半透明卡片、锐利深炭黑（#18181b）易读文字，以及彩虹棱镜渐变的卡片描边与渐变按钮。（外观：仅浅色（原生））
- **适合场景**：现代金融科技与支付品牌、无代码建站工具、创意营销落地页、年轻消费品牌官网
- **不适合场景**：暗黑沉浸式代码编辑器、军事工业风监控大屏、极度严肃的医疗诊断界面
- **参考产品 / 网站**：Stripe 官网网格渐变、Framer 落地页、MeshGradient 创意品牌站
- **Prompt 片段**：`Design a bright light-mode Gradient Mesh UI with a sunlit multi-point prismatic mesh canvas smoothly blending warm peach (#ffd1b3), electric rose (#f9a8d4), sky blue (#93c5fd), fresh mint (#a7f3d0), and soft butter yellow. Top it with clean translucent white ceramic cards (rgba(255,255,255,0.78), blur 16px), crisp charcoal ink (#18181b), prismatic gradient borders on key highlights, and a vibrant indigo-to-rose-to-orange CTA.`

---

## 潮流、复古与实验交互（22 种）

> 高辨识度的文化美学、复古数字风格与前沿交互范式。

### `brutalism` · 粗野主义（Brutalism）
- **视觉特征**：以灰白底 #e5e5e5/#ffffff 搭配刺眼纯黄 #ffff00、纯红 #ff0000 与默认超链接蓝 #0000ee；全零圆角配 2–3px 实心黑框、无阴影与原生 Times/Courier 混排，彻底拒绝精致修饰。（外观：仅浅色（原生））
- **适合场景**：实验艺术展、独立音乐人官网、反主流文化媒体、开发者极客清单页
- **不适合场景**：企业级 SaaS、金融医疗等强信任业务、面向大众消费者的电商平台
- **参考产品 / 网站**：Craigslist、Brutalist Websites、Drudge Report、Balenciaga 早期实验页
- **Prompt 片段**：`Design a raw 1990s Web Brutalism interface with stark #e5e5e5 and #ffffff surfaces, jarring #ffff00 and #ff0000 blocks, and classic underlined #0000ee links. Use zero border-radius, harsh 2px solid #000000 grid boxes, raw Times serif paired with monospace metadata, and unpolished beveled browser controls with zero smooth polish.`

### `neubrutalism` · 新粗野主义（Neubrutalism）
- **视觉特征**：暖奶油底 #fffbeb 配 2.5px 粗黑描边与 4px 45° 实心黑偏移投影，明黄 #fde047、粉红 #f472b6、薄荷绿 #4ade80、天青 #38bdf8 色块分区，搭配粗黑无衬线体与微倾贴纸卡片，兼具潮流玩味与清晰层级。（外观：仅浅色（原生））
- **适合场景**：独立开发者工具、创作者变现平台、潮流品牌营销页、年轻人社区与设计工具
- **不适合场景**：严肃政务金融、医疗健康、奢侈品高端官网及高密度专业表格系统
- **参考产品 / 网站**：Gumroad、Figma Config / Community、Lemonsqueezy 活动页、Read.cv 周边专题
- **Prompt 片段**：`Build a modern Neubrutalism web interface on a warm cream #fffbeb canvas with crisp 2.5px solid #000000 outlines and hard 4px 4px 0 #000000 offset shadows. Use vivid flat color-blocked modules (#fde047 yellow KPI card, #f472b6 pink CTA, #4ade80 mint and #38bdf8 cyan tags), bold Space Grotesk black typography, subtle 6px corners, and a slightly tilted quote sticker.`

### `vibrant-block` · 活力色块（Vibrant & Block-based）
- **视觉特征**：摒弃粗黑描边，直接以饱和钴蓝 #2563eb、电光珊瑚红 #ff4d4f、明黄 #facc15、深墨 #0f172a 与纯白块面紧密咬合；圆角 8–10px、强对比几何展示字体，整体呈现高能量现代平面海报感。（外观：仅浅色（原生））
- **适合场景**：品牌活动着陆页、青年消费品、创意机构作品集、音乐节与文化盛典专题
- **不适合场景**：需要长时间专注阅读的文档工具、低干扰后台系统、极简高端奢侈品站点
- **参考产品 / 网站**：Spotify Wrapped、Mailchimp 品牌改版、Miro 活动页、Bloomberg Businessweek 专题
- **Prompt 片段**：`Create a high-energy Vibrant Block-based poster UI composed of interlocking saturated rectangular modules without harsh black outlines. Combine a cobalt #2563eb top bar, midnight #0f172a headline card, electric coral #ff4d4f KPI block, crisp white task block, and canary #facc15 quote strip with bold geometric display typography and clean 10px radii.`

### `memphis-design` · 孟菲斯（Memphis Design）
- **视觉特征**：浅奶油底 #fef9e7 铺陈折线、三角、波浪与圆点几何纹理，明黄 #ffbe0b、孔雀青 #2ec4b6 与粉红 #ff6b9d 配合 2px 深靛 #1a1a2e 边线及彩色偏移实心阴影，充满 80 年代意大利后现代趣味。（外观：仅浅色（原生））
- **适合场景**：少儿与潮玩品牌、文创活动专题、趣味测试 H5、节日营销与创意播客站点
- **不适合场景**：B2B 严肃管理系统、金融风控看板、法律与医疗专业信息门户
- **参考产品 / 网站**：Memphis Milano 档案站、Saved by the Bell 复古专题、Canva 80s 主题模板
- **Prompt 片段**：`Design a playful 1980s Memphis Design interface on a buttercream #fef9e7 background patterned with inline geometric squiggles, zigzags, triangles, and polka dots. Frame flat pastel-neon modules (#2ec4b6 teal, #ff6b9d pink, #ffbe0b yellow) with 2px solid #1a1a2e borders and colorful solid offset shadows using bold geometric display typography.`

### `y2k-aesthetic` · Y2K 千禧风（Y2K Aesthetic）
- **视觉特征**：银蓝紫粉虹彩渐变背景点缀星芒，顶部采用 3D 液态镀铬金属胶囊导航，卡片呈半透冰白反光质感，主交互使用高光泡泡糖粉 #ff2a9d 与赛博蓝 #0066ff 凝胶胶囊按钮，还原千禧年前卫怀旧感。（外观：仅浅色（原生））
- **适合场景**：潮流服饰与美妆、虚拟偶像/音游官网、Z 世代社交娱乐与音乐专辑宣发页
- **不适合场景**：企业办公协作套件、传统金融政务网站、注重长期阅读舒适度的知识库
- **参考产品 / 网站**：Heaven by Marc Jacobs、NewJeans 视觉站、Windows Media Player / Winamp 2000s 美学
- **Prompt 片段**：`Craft a glossy 2000s Y2K Aesthetic UI over an iridescent lavender-silver-cyan gradient (#d8e2ff to #f5d0fe to #c7f9ff) sprinkled with subtle sparkle stars. Feature a beveled liquid-chrome metallic pill navigation bar, icy specular white glass panels, bubblegum pink #ff2a9d and cyber-blue #0066ff gel pill buttons with top highlights, and futuristic rounded typography.`

### `vaporwave` · 蒸汽波（Vaporwave）
- **视觉特征**：深紫靛蓝 #14082b 过渡至霓虹品红 #ff2a85 与落日桃橙 #ff9e64，底部延伸青色 #00f5d4 透视网格地平线；半透暗紫窗口带霓虹外发光描边与等宽字，呈现 80–90 年代合成器浪潮的梦幻怀旧感。（外观：仅深色（原生））
- **适合场景**：电子音乐/Synthwave 厂牌、独立复古游戏、潮流活动夜场、创意个人主页
- **不适合场景**：日间高频办公工具、医疗政务系统、需要高效率信息扫描的商业后台
- **参考产品 / 网站**：Poolsuite FM、Hotline Miami 专题站、Bandcamp Synthwave 厂牌页
- **Prompt 片段**：`Design a dark-only Vaporwave / Synthwave UI with a deep indigo-to-magenta-sunset backdrop (#14082b to #59165e) anchored by a neon cyan #00f5d4 perspective wireframe horizon grid. Style semi-transparent dark violet windows with glowing #ff5ebc pink and #00f5d4 cyan borders, neon text bloom, sunset gradient primary buttons, and retro monospace accents.`

### `retro-futurism` · 复古未来（Retro-Futurism）
- **视觉特征**：暖炭黑 #14100c 叠微弱 CRT 水平扫描线，高辨识琥珀荧光 #ff9f1c 与焦橙 #ff5400 发光读数，硬朗直角航天仪表面板配发光指示灯与背光实体按键，还原 70–80 年代 NASA 磁带未来主义。（外观：仅深色（原生））
- **适合场景**：硬核科幻游戏官网、合成器/音频硬件软件、开发者极客监控面板、航天主题展览
- **不适合场景**：母婴生活消费、轻快电商购物、面向普通大众的温和社交产品
- **参考产品 / 网站**：Alien 电影 MU/TH/UR 终端、Teenage Engineering 复古合成器、Fallout Pip-Boy 琥珀主题
- **Prompt 片段**：`Build a 1970s-80s NASA Cassette-Futurism CRT terminal interface on warm charcoal #14100c with subtle horizontal phosphor scanlines. Use glowing amber #ff9f1c and burnt-orange #ff5400 readouts, crisp technical monospace and sci-fi headers, modular dark bronze hardware panels with LED accents, and backlit physical console buttons.`

### `cyberpunk-ui` · 赛博朋克（Cyberpunk UI）
- **视觉特征**：深邃暗黑 #08070f 底色搭配标志性电光赛博黄 #fcee0a 顶栏与主按钮，辅以霓虹洋红 #ff003c、赛博青 #00f0ff 发光边框、45° 切角多边形容器与斜向黑黄警戒条纹，充满反乌托邦硬核科技张力。（外观：仅深色（原生））
- **适合场景**：赛博题材游戏与电竞平台、黑客马拉松、硬件超频工具、潮流科技潮牌发布页
- **不适合场景**：政务金融、医疗教育、温和亲子内容及长时间文字办公应用
- **参考产品 / 网站**：Cyberpunk 2077 官网、ROG 玩家国度专题、Arasaka / Night City HUD 概念站
- **Prompt 片段**：`Design a Night City Cyberpunk UI on pitch-dark #08070f with an electric cyber-yellow #fcee0a header accented by diagonal black-and-yellow hazard stripes. Apply 45-degree chamfered corners via clip-path on cards and buttons, neon crimson #ff003c and cyan #00f0ff glowing borders, and sharp sci-fi plus monospace telemetry typography.`

### `hud-scifi-fui` · 科幻 HUD（HUD / Sci-Fi FUI）
- **视觉特征**：深午夜蓝 #020b14 铺叠同心雷达环与坐标网格，面板以极细 1px 半透青色 #00e5ff 线框加四角亮青 L 形准星锁定，KPI 采用青色环形进度仪表，全等宽遥测字体营造战术航天控制室感。（外观：仅深色（原生））
- **适合场景**：无人机/航天与智驾演示大屏、科幻影游 UI、实时安防态势感知与科技发布会
- **不适合场景**：日常消费级移动应用、内容阅读博客、温和品牌官网与基础表单业务
- **参考产品 / 网站**：Iron Man Jarvis FUI、SpaceX Crew Dragon 演示界面、Territory Studio 影游概念
- **Prompt 片段**：`Create a dark Aerospace HUD / Sci-Fi FUI interface on midnight radar-blue #020b14 with faint concentric radar rings and a fine cyan coordinate grid. Frame translucent telemetry panels with 1px #00e5ff wireframes and bright corner L-brackets, display KPI metrics inside a glowing cyan circular arc ring, and use crisp monospace and sci-fi type.`

### `pixel-art` · 像素风（Pixel Art）
- **视觉特征**：深星空像素底 #0d0e21 嵌套经典 16-bit 深靛 #1a1c3c RPG 窗口，阶梯式双重白黑像素边框、明黄 #facc15 像素投影标题、分段式绿色 HP 进度条与“▶ ”光标主按钮，怀旧街机氛围拉满。（外观：仅深色（原生））
- **适合场景**：独立像素游戏官网、复古活动专题、游戏化学习与成就系统、极客个人主页
- **不适合场景**：严谨商务办公套件、高端金融理财、追求高清精致摄影展示的电商站点
- **参考产品 / 网站**：NES.css、RPGUI、Stardew Valley 官网、Final Fantasy 经典菜单界面
- **Prompt 片段**：`Design a classic 8-bit/16-bit Retro RPG Pixel Art interface with deep indigo #1a1c3c panels over a dark starry pixel backdrop #0d0e21. Use crisp zero-radius stepped double borders (#ffffff and #090a14 with #5f6caf inner bevel), golden #facc15 shadowed pixel headers, a blocky segmented green HP bar for progress, and a primary button prefixed with a ▶ pixel cursor.`

### `chromatic-aberration` · 色差故障（Chromatic Aberration / RGB Split）
- **视觉特征**：近黑 #0a0a0f 画布叠微弱 VHS 水平追踪纹，标题、数字与容器边界施加 -2px 青色 #00ffff 与 +2px 玫红 #ff0055 双重 RGB 色差偏移阴影，辅以克制微颤动效，呈现模拟信号故障冲击力。（外观：仅深色（原生））
- **适合场景**：先锋电子音乐、潮牌快闪页、科技艺术装置、影视特效与游戏宣传站点
- **不适合场景**：长文本阅读页面、视障友好要求高的公共服务、日常高频工作效率工具
- **参考产品 / 网站**：TikTok 早期故障视觉、Spider-Verse 官网特效、Awwwards 先锋视觉实验站
- **Prompt 片段**：`Create a dark Chromatic Aberration / VHS Glitch UI on near-black #0a0a0f with subtle horizontal tracking scanlines. Apply dramatic RGB-split cyan #00ffff (-2px) and magenta #ff0055 (+2px) text shadows on headlines and KPIs, offset cyan/magenta double box-shadow borders on dark cards, and stark white-on-black grotesk and monospace typography.`

### `vintage-analog` · 复古胶片（Vintage Analog / Retro Film）
- **视觉特征**：泛黄相纸底 #f4ecd8 左侧带深棕 35mm 胶片齿孔边条，右上角散落暖琥珀柯达漏光晕；褪色棕褐 #3b2f26 衬线标题、橄榄绿与赤陶 #bc6c25 虚线邮戳标签，以及微倾宝丽来 KPI 卡片。（外观：仅浅色（原生））
- **适合场景**：独立摄影师作品集、胶片社区、复古咖啡/手作生活品牌、文化刊物与播客
- **不适合场景**：前沿 AI/硬核科技产品、现代金融交易终端、高实时性数据监控平台
- **参考产品 / 网站**：VSCO 胶片专题、Lomography 官网、Kinfolk 复古摄影专栏、Dazz 相机主页
- **Prompt 片段**：`Design a Vintage Analog 35mm Film UI on warm cream #f4ecd8 paper with a dark #261e19 vertical sprocket-hole film strip along the left edge and a subtle warm amber Kodak light-leak glow in the top-right corner. Pair faded sepia #3b2f26 serif headings with monospace typewriter metadata, a tilted Polaroid-style KPI card, and dashed olive #6b705c and terracotta #bc6c25 stamp tags.`

### `gen-z-maximalism` · Z 世代极繁（Gen Z Chaos / Maximalism）
- **视觉特征**：酸绿 #d9f99d、热粉 #f472b6 与钴蓝 #3b82f6 棋盘格渐变打底，纯白高对比内容卡片搭配粗黑虚实框、旋转胶囊贴纸与展示体/像素体/斜体衬线碰撞混排，热闹混乱却依然清晰可读。（外观：仅浅色（原生））
- **适合场景**：Z 世代潮流社区、独立音乐与潮玩发售、校园文化节、创意自媒体个人页
- **不适合场景**：企业级 B2B 工具、银行保险政务、中老年群体及追求克制简约的商务站点
- **参考产品 / 网站**：Brat 视觉营销专题、MSCHF 官网、Depop 活动页、Cargo 独立青年艺术站
- **Prompt 片段**：`Build a loud Gen Z Maximalism internet-zine interface over a vibrant checkerboard and acid-lime #d9f99d, hot-pink #f472b6, and cobalt #3b82f6 patchwork backdrop. Mix contrasting display, pixel, and italic serif fonts on crisp white legible sticker cards with thick black borders, dashed frames, subtle playful rotations, and chunky glossy pill stickers.`

### `anti-polish-raw` · 反精致手作感（Anti-Polish / Raw Aesthetic）
- **视觉特征**：原始新闻纸底 #f5f1e6 印淡方格线，手写体标题下扫过明黄荧光笔痕，容器采用不规则手绘抖动圆角与虚线墨迹，引用卡顶部贴半透米色美纹纸胶带，保留真实未经打磨的手作温度。（外观：仅浅色（原生））
- **适合场景**：独立设计师/插画师笔记、创意工作坊、独立出版 Zine、慢生活与手作社群
- **不适合场景**：高精度工业/金融 SaaS、大型科技品牌主站、需要高度标准化规范的企业后台
- **参考产品 / 网站**：Excalidraw、Rough.js 演示站、Are.na 独立志、独立插画师扫描作品集
- **Prompt 片段**：`Design an Anti-Polish Raw handcrafted sketchbook UI on newsprint #f5f1e6 with a faint graph-paper grid. Use irregular hand-drawn organic border radii, rough dashed ink dividers (#2b2623), a yellow highlighter swipe behind handwritten headings, a semi-transparent masking-tape strip holding the quote card, and raw handwriting paired with monospace annotations.`

### `kinetic-typography` · 动态文字（Kinetic Typography）
- **视觉特征**：纯粹黑底 #0d0d0d 上以超大紧字距展示体与 42px 电光酸橙 #ff4d00 巨型数字为主视觉主角，顶栏底部嵌入缓慢流动的橙白动态条纹，摒弃冗余装饰，靠极致字体张力与色块反差驱动视线。（外观：仅深色（原生））
- **适合场景**：创意设计机构、年度趋势报告、品牌发布会专题、时尚与先锋文化展览
- **不适合场景**：复杂多层级企业表单、数据密集型 BI 报表、轻量工具类日常高频界面
- **参考产品 / 网站**：Dia Studio、Studio Dumbar、OFFF 巴塞罗那设计节、Spotify Design 专题
- **Prompt 片段**：`Create a dark Kinetic Typography poster UI on stark #0d0d0d where oversized ultra-tight display type is the sole hero. Feature a monumental electric acid-orange #ff4d00 KPI numeral with subtle horizontal kinetic motion, an animated orange-and-white ticker stripe under the header, crisp white high-contrast editorial rows, and a bold orange typographic quote band.`

### `parallax-storytelling` · 视差叙事（Parallax Storytelling）
- **视觉特征**：深蓝暮色 #0b1220 至远山剪影构成多层大气景深，辅以温暖落日金 #f59e0b 光晕与右侧垂直滚动进度轨；半透磨砂章节卡片配优雅衬线标题，营造电影级沉浸式滚动叙事氛围。（外观：仅深色（原生））
- **适合场景**：品牌故事专题页、纪录片/文旅长图叙事、旗舰硬件产品发布页、年度回顾
- **不适合场景**：高频交互后台管理、即时通讯工具、需要快速直达功能的实用表单页
- **参考产品 / 网站**：Apple 产品叙事页、The New York Times 交互特稿、Firewatch 官网、National Geographic 专题
- **Prompt 片段**：`Design a cinematic dark Parallax Storytelling UI with layered twilight mountain silhouettes (#0b1220 to #283852) and a warm golden-hour #f59e0b horizon glow. Include a sleek vertical scroll-progress indicator rail with a glowing amber thumb along the right edge, frosted translucent narrative chapter cards, luminous serif headings, and warm amber primary actions.`

### `motion-driven` · 动效驱动（Motion-Driven）
- **视觉特征**：清爽浅灰 #f8f9fc 与深炭 #0c0e14 双模式舞台，融入电光紫 #7c3aed 至玫红 #ec4899 流体渐变与错落偏移卡片队列，KPI 卡片轻微悬浮呼吸，传达流畅编排的弹簧物理动效语言。（外观：支持亮 / 暗切换）
- **适合场景**：前沿 SaaS 产品官网、动效设计工具、创意消费级应用、开发者工具着陆页
- **不适合场景**：严格限制动效的无障碍极简政务、老旧低性能终端、传统工业报表界面
- **参考产品 / 网站**：Framer、Stripe Press、Linear 官网动效页、Spline / Rive 官网
- **Prompt 片段**：`Build a dual-theme Motion-Driven UI (clean #f8f9fc light stage and #0c0e14 dark stage) accented by electric violet-to-fuchsia gradients (#7c3aed to #ec4899). Showcase choreographed spring energy through staggered horizontal card offsets with colored kinetic left rails, a gently floating KPI card, glowing gradient pill tabs, and smooth rounded pill controls.`

### `micro-interactions` · 微交互（Micro-interactions）
- **视觉特征**：干净利落的 #f6f7fb / #12141c 双色画布聚焦交互细节：每条任务内置真实态拨动开关（绿开/紫进/灰关），导航含滑动指示条，输入框带清晰焦点光环，按钮拥有 3px 立体底座按压反馈。（外观：支持亮 / 暗切换）
- **适合场景**：效率工具与设置面板、设计系统组件库展示、现代 SaaS 控制台、移动交互应用
- **不适合场景**：纯静态海报展示、强艺术实验性叙事站点、完全无交互的信息公告板
- **参考产品 / 网站**：Rauno Freiberg 交互实验、Family App、Vercel Geist UI、Apple iOS 系统控件
- **Prompt 片段**：`Design a dual-theme Micro-interactions tactile UI (#f6f7fb light and #12141c dark) where every control communicates crisp stateful feedback. Include authentic pill toggle switches before each list item (emerald ON, indigo active, neutral OFF), an active tab indicator bar, a focused input with a subtle indigo ring, and tactile buttons with 3px bottom press-state depth.`

### `interactive-cursor` · 光标交互（Interactive Cursor Design）
- **视觉特征**：深灰黑 #0b0c10 创意展厅底色透出酸绿 #bef264 径向聚光灯晕，列表第二行呈现光标悬停磁吸高亮，右下角主按钮旁悬浮发光环形十字自定义光标，彰显高端创意机构的光标即工具哲学。（外观：仅深色（原生））
- **适合场景**：顶尖创意设计机构、交互艺术作品集、品牌数字体验站、Awwwards 风格展示页
- **不适合场景**：移动端触屏优先产品、传统企业 ERP 后台、需要零学习成本的大众公共服务
- **参考产品 / 网站**：Active Theory、Locomotive 机构官网、Cuberto、Awwwards SOTD 创意作品集
- **Prompt 片段**：`Create a dark creative-agency Interactive Cursor UI on a #0b0c10 gallery canvas illuminated by subtle lime #bef264 radial spotlights. Highlight an active magnetized row in the list, give the lime pill CTA a soft magnetic halo, and render a crisp floating circular custom cursor reticle with crosshair near the primary action alongside refined Space Grotesk typography.`

### `ai-native-ui` · AI 原生界面（AI-Native UI）
- **视觉特征**：极简低噪的 #fafafc / #0e0f14 双色画布去除厚重框架，引用区化作带“✦”星标与闪烁流式光标“▍”的助手气泡，底部输入栏环绕靛紫青虹彩渐变细边，呈现新一代对话与 Agent 协作体验。（外观：支持亮 / 暗切换）
- **适合场景**：AI 对话助手、Agent 工作流平台、智能搜索与知识问答、Copilot 副驾驶界面
- **不适合场景**：传统密集表格录入系统、强游戏化视觉娱乐、无需智能辅助的静态展示页
- **参考产品 / 网站**：Claude、ChatGPT、Perplexity、Raycast AI / Linear Agent
- **Prompt 片段**：`Design a dual-theme AI-Native conversational workspace (#fafafc light and #0e0f14 dark) with minimal chrome and generous breathing room. Style the quote as a soft-tinted assistant response bubble prefixed with a ✦ spark and a blinking streaming cursor ▍, and frame the bottom pill prompt composer with a subtle iridescent indigo-violet-cyan gradient border.`

### `zero-interface` · 零界面（Zero Interface）
- **视觉特征**：极致克制的 #fbfbfb / #0a0b0d 双色纯画布，彻底消除卡片边框、背景块与厚重按钮；仅以柔和呼吸光晕衬托超细字重 40px 悬浮数字，辅以微小色点与底线幽灵文字控件，让界面隐入环境。（外观：支持亮 / 暗切换）
- **适合场景**：专注写作与冥想应用、环境计算与智能家居面板、极简日程与状态概览屏
- **不适合场景**：复杂多步骤商业后台、强转化促销电商、需要明显操作引导的新手密集表单
- **参考产品 / 网站**：iA Writer、Nothing Ambient 模式、Rabbit / Humane 环境交互概念、Muji 极简数字屏
- **Prompt 片段**：`Create a dual-theme Zero Interface ambient UI on an ultra-calm #fbfbfb light or #0a0b0d dark canvas with zero boxes, zero card borders, and zero heavy button fills. Center attention on a serene ultra-lightweight 40px KPI numeral over a gentle breathing radial halo, open-air borderless rows with tiny colored status dots, and whisper-quiet underline-only ghost controls.`

### `voice-first-multimodal` · 语音优先多模态（Voice-First Multimodal）
- **视觉特征**：深空炭黑 #090a12 弥散青紫粉星云光晕，品牌图标化作发光虹彩声波球，KPI 并排展示青紫粉多段音频波形可视化，底部输入栏带麦克风图标与霓虹聆听光环，营造自然语音多模态交互感。（外观：仅深色（原生））
- **适合场景**：智能语音助手、车载/穿戴多模态交互、AI 实时语音对话、播客与音频转写产品
- **不适合场景**：静音办公环境高频键鼠表格录入、纯静态图文门户、传统纸质单据打印系统
- **参考产品 / 网站**：OpenAI ChatGPT Voice Mode、Apple Siri 新版光晕、Humane / Gemini Live 界面
- **Prompt 片段**：`Design a dark Voice-First Multimodal assistant UI on cosmic charcoal #090a12 with iridescent cyan-violet-pink ambient glow. Feature a glowing voice orb logo, an inline cyan-violet-pink acoustic waveform bar visualizer inside the KPI card, translucent spoken-response list cards, and a glowing microphone pill listening bar at the bottom.`

---

## 移动端专用风格（17 种）

> 针对竖屏触控与移动场景设计的视觉语言（统一以移动端视口框架展示）。

### `minimalist-monochrome` · 极简单色（Minimalist Monochrome）
- **视觉特征**：以纯白屏面与高对比纯黑墨水为主色，内部卡片与按钮严格 0px 直角，辅以 1px 黑细线分割与反白黑底主按钮；衬线体标题搭配等宽字体数据，克制锐利且无多余动效。（外观：仅浅色（原生））
- **适合场景**：极简阅读器、高端设计杂志 App、建筑与摄影作品集移动端、深度写作工具
- **不适合场景**：需要丰富状态色区分的复杂看板、娱乐社交产品、儿童与游戏类应用
- **参考产品 / 网站**：The New York Times App、Nothing OS、Kinfolk Mobile、iA Writer
- **Prompt 片段**：`Design a Minimalist Monochrome mobile UI inside a crisp phone viewport: pure #ffffff canvas over warm stone backdrop, strict 0px corner radius on all internal cards, inputs, and buttons, 1px solid #000000 hairline dividers, inverted pure-black primary CTA, and editorial serif headings paired with monospace metrics and high-contrast typographic hierarchy.`

### `bauhaus` · 包豪斯（Bauhaus (包豪斯)）
- **视觉特征**：在深炭背景衬托下以暖米白屏面承载包豪斯红、蓝、黄三原色功能块，融入圆/方/三角几何符号；2px 纯黑实线边框叠加 3px 硬偏移阴影，搭配强几何感无衬线字体，机械感鲜明。（外观：仅浅色（原生））
- **适合场景**：艺术展览导览 App、创意音乐合成器、设计工具移动端、潮流品牌活动页
- **不适合场景**：传统银行政务系统、长时间文字阅读类应用、低刺激医疗健康工具
- **参考产品 / 网站**：Teenage Engineering Field、Bauhaus Archiv App、Swatch Mobile、MoMA Audio
- **Prompt 片段**：`Design a Bauhaus mobile UI inspired by constructivist poster design: warm cream #f4f0e6 screen framed over charcoal #1c1c1c, bold primary color blocking (red #d62828, blue #003f88, yellow #f7b801), geometric circle/square/triangle status markers, heavy 2px solid #111111 borders with crisp 3px hard offset shadows, and bold geometric grotesk typography.`

### `terminal-cli-mobile` · 终端命令行（Terminal CLI (Mobile)）
- **视觉特征**：纯黑 OLED 屏面叠加微弱扫描线与荧光矩阵绿字色，全局采用等宽字体并保留 ❯ 命令提示符、方括号 ASCII 状态标签与闪烁绿色方块光标，辅以柔和绿光边框，充满外勤极客气质。（外观：仅深色（原生））
- **适合场景**：移动运维 SSH 客户端、开发者效率工具、加密资产极客钱包、服务器告警终端
- **不适合场景**：大众消费电商、生活美妆社区、面向非技术人群的日常办公应用
- **参考产品 / 网站**：Termius、Blink Shell、Warp Mobile、Flipper Zero App
- **Prompt 片段**：`Design a Terminal CLI Mobile UI with a field-operative OLED aesthetic: pitch-black #040a04 screen with subtle green scanlines, phosphor matrix green #22ff66 primary ink and #15803d dim borders, monospace typography everywhere, ❯ command prompt prefixes, bracketed [STATUS] ASCII tags, and a subtle blinking green block cursor.`

### `enterprise-saas-mobile` · 企业 SaaS（Enterprise SaaS (Mobile)）
- **视觉特征**：以清爽浅灰白（暗色为深石板蓝）为底色，头部采用靛蓝到紫罗兰渐变 KPI 横幅，列表与输入框采用 12px 圆角微投影卡片及柔和状态胶囊，支持明暗双主题无缝切换，专业可信。（外观：支持亮 / 暗切换）
- **适合场景**：B2B 移动审批、项目协作与周报 App、CRM 移动工作台、企业数据分析客户端
- **不适合场景**：追求先锋艺术突破的品牌展页、强情绪化娱乐社交与二次元应用
- **参考产品 / 网站**：Linear Mobile、Stripe Dashboard App、Slack、Notion Mobile
- **Prompt 片段**：`Design an Enterprise SaaS Mobile UI supporting both light (#f8fafc) and dark (#0f172a) modes: feature an indigo-to-violet gradient KPI header (#4f46e5 to #7c3aed), crisp 12px rounded cards with subtle 1px borders and soft shadows, refined pill tabs, semantic status chips, and trustworthy polished B2B mobile spacing.`

### `modern-dark-cinema` · 现代暗色（影院感）（Modern Dark (Cinema Mobile)）
- **视觉特征**：深邃丝绒黑屏面自顶部洒下靛蓝至紫罗兰氛围聚光，卡片采用低透明度暗色磨砂玻璃与细腻内高光描边，配发光青蓝-靛紫渐变数字与主按钮，营造高级沉浸的夜间影院质感。（外观：仅深色（原生））
- **适合场景**：流媒体影音 App、播客与音乐播放器、高端智能家居控屏、夜间阅读与冥想产品
- **不适合场景**：户外强光高频扫码工具、高信息密度财务表格、必须亮底打印的文档应用
- **参考产品 / 网站**：Apple TV App、Spotify Mobile、Arc Search Dark、Raycast iOS
- **Prompt 片段**：`Design a Modern Dark Cinema mobile UI: deep velvety #07070c OLED canvas lit by a soft overhead indigo-violet ambient spotlight, layered dark frosted-glass cards (rgba(255,255,255,0.06) with 1px rgba(255,255,255,0.1) hairlines and inner top highlights), luminous cyan-to-indigo gradient highlights, and a sleek nocturnal atmosphere.`

### `saas-high-tech-boutique` · SaaS 高科技精品（SaaS Mobile (High-Tech Boutique)）
- **视觉特征**：以干净冷白金融科技屏面为基底，采用 Calistoga 粗衬线标题 + 无衬线正文 + 等宽数字的三重混搭；搭配玻璃高光描边指标卡与电光钴蓝渐变全圆角胶囊主按钮，精致克制而具未来感。（外观：仅浅色（原生））
- **适合场景**：精品金融科技钱包、新锐数字银行 App、高端 SaaS 移动客户端、AI 效率助手
- **不适合场景**：传统重工业 ERP、大促拼团下沉电商、强调复古做旧质感的手账产品
- **参考产品 / 网站**：Mercury Mobile、Ramp Mobile、Revolut、Wise App
- **Prompt 片段**：`Design a High-Tech Boutique SaaS mobile UI in the spirit of modern fintech apps: crisp #f7f9fc canvas on an electric-blue studio backdrop, signature dual typography pairing expressive Calistoga serif headings with clean sans-serif UI labels and monospace metrics, glass-rimmed KPI tile, and electric cobalt (#0052ff) gradient pill primary buttons.`

### `kinetic-brutalism-mobile` · 动态粗野（Kinetic Brutalism (Mobile)）
- **视觉特征**：纯黑、纯白与刺眼酸黄构成极致街头冲击力，搭配超大紧排粗黑展示字体、2.5px 纯黑粗分隔栏、斜切激活标签与动态条纹跑马灯引用栏，视觉张力与节奏感拉满。（外观：仅浅色（原生））
- **适合场景**：潮牌发售与球鞋抽签 App、独立音乐节/电音票务、街头文化杂志、先锋创意活动
- **不适合场景**：金融理财与保险产品、老年适老化应用、需要平静专注的医疗或政务服务
- **参考产品 / 网站**：MSCHF App、DICE Tickets、SSENSE Mobile、Hypebeast App
- **Prompt 片段**：`Design a Kinetic Brutalism mobile UI with loud street-zine energy: stark #000000, #ffffff, and acid-yellow #eaff00 palette, oversized tightly tracked bold display headings, thick 2.5px solid black bars, skewed ticker-style active tabs, animated diagonal hazard stripe accents, and hard offset shadows.`

### `flat-touch-first` · 扁平触屏优先（Flat Design Mobile (Touch-First)）
- **视觉特征**：彻底摒弃投影与渐变，以明亮珊瑚红顶栏、纯正钴蓝指标块与柔和浅灰列表行构筑纯平 2D 海报构图；采用大圆角矩形高触控热区按钮和清晰几何无衬线体，识别极快。（外观：仅浅色（原生））
- **适合场景**：高频工具类 App、公共交通与出行购票、快餐点单小程序、跨平台轻量业务端
- **不适合场景**：强调拟物奢华材质的高端珠宝品牌、3D 空间沉浸式游戏或影视娱乐应用
- **参考产品 / 网站**：Duolingo 早期扁平系、Citymapper、Todoist Mobile、Google Keep
- **Prompt 片段**：`Design a Touch-First Flat Design mobile UI with strictly zero shadows and zero gradients: vivid solid 2D color blocking featuring a bright coral #ff5a5f header, crisp cobalt #1d4ed8 KPI tile, clean flat list rows, generous high-touch-target flat rectangular buttons, and bold geometric sans-serif typography.`

### `material-3-expressive` · Material 3 表现力（Material 3 Expressive (Mobile)）
- **视觉特征**：汲取 2025 Material 3 Expressive 灵动体系，运用浆果紫红、蜜桃粉与薄荷绿的高活力色调容器（支持深梅红暗色模式），交替使用不对称大圆角、方圆与全胶囊造型，充满弹性表现力。（外观：支持亮 / 暗切换）
- **适合场景**：新一代 Android 原生应用、社交与生活记录、健康运动追踪、个性化消费级 App
- **不适合场景**：强品牌固定色且不容偏离的传统金融系统、严肃冷峻的军事工业监控端
- **参考产品 / 网站**：Google Pixel 2025 Apps、Android 16 Material 3 Expressive、Google Clock
- **Prompt 片段**：`Design a Google Material 3 Expressive mobile UI supporting light (#fff8f9) and dark (#1c1016) tonal themes: vibrant dynamic color palette pairing lush berry-magenta (#a83279), soft peach (#ffd8e4), and lime-mint (#d0f0c0), playful contrasting asymmetric shapes (24px asymmetric squircles alternating with pill cards), expressive bold display headings, and springy stadium-pill buttons.`

### `neo-brutalism-mobile` · 新粗野（移动）（Neo Brutalism (Mobile)）
- **视觉特征**：在淡紫波点背景上呈现暖奶白屏面，明黄导航栏、炽红指标块与淡紫引用卡片均配有 2.5px 纯黑边框与 3px 硬偏移黑投影，辅以微倾斜贴纸状状态胶囊，趣味十足且辨识度极高。（外观：仅浅色（原生））
- **适合场景**：Z 世代兴趣社区、创作者变现工具、潮流市集与盲盒电商、独立趣味效率 App
- **不适合场景**：传统银行财富管理、医院挂号与严肃政务服务、超长篇学术文献阅读器
- **参考产品 / 网站**：Gumroad Mobile、Figma Config App、Poolsuite、Luma Mobile
- **Prompt 片段**：`Design a Neo-Brutalism mobile UI with playful pop-art sticker energy: warm cream #fff9eb screen over a soft violet #c4b5fd halftone backdrop, thick 2.5px solid #000000 borders, hard 3px 3px 0 #000000 offset shadows, vibrant color blocks in hot red #ff3b5c, vivid yellow #ffe135, and soft lilac #d8b4fe, plus subtly tilted sticker status pills.`

### `bold-typography-poster` · 大字海报（Bold Typography (Mobile Poster)）
- **视觉特征**：深炭展示台上托起暖纸白宽幅报刊屏面，去掉一切卡片外壳，仅靠巨幅衬线标题、超大朱红 86% 视觉锚点、极简细分隔线与大量留白建立层级，底部采用纯下划线编辑部 CTA。（外观：仅浅色（原生））
- **适合场景**：高端时尚与文化资讯 App、独立播客专题页、艺术策展与品牌故事流、深度长文产品
- **不适合场景**：多字段复杂表单录入、高频多状态切换的即时工具、需要强按钮引导的下沉应用
- **参考产品 / 网站**：Bloomberg Mobile、Wallpaper*、Aesop Mobile、Monocle App
- **Prompt 片段**：`Design a Bold Typography Poster mobile UI modeled after a broadsheet editorial layout: warm newsprint #f7f4ee screen over a dark #181818 gallery backdrop, oversized edge-to-edge black serif headline paired with a massive vermilion #e63946 hero metric, stark negative space with crisp 1px horizontal rules instead of cards, and classic editorial underline CTAs.`

### `academia-scholarly` · 学院书卷（Academia (Scholarly Mobile)）
- **视觉特征**：以深红木皮革质感背景映衬微暗角泛黄羊皮纸屏面，仿古黄铜双细线贯穿顶栏与边框；拱形藏书票风格指标框配绯红火漆印章点缀与典雅衬线字体，尽显书卷与古典图书馆气息。（外观：仅浅色（原生））
- **适合场景**：古典文献与电子书阅读 App、博物馆数字导览、人文笔记与知识库、葡萄酒/茶饮品鉴
- **不适合场景**：科技感极强的实时交易终端、电竞直播软件、快节奏短视频信息流产品
- **参考产品 / 网站**：The Marginalian、Readwise Reader Classic、Letterboxd Editorial、Moleskine Studio
- **Prompt 片段**：`Design a Dark Academia Scholarly mobile UI: warm aged parchment #f3ead8 screen framed in rich mahogany #2c1810 leather backdrop, antique brass #b08d57 double-hairline borders, an arch-top bookplate KPI frame, deep crimson #7f1d1d wax-seal accents and primary button, and classical editorial serif typography throughout.`

### `cyberpunk-mobile-hud` · 赛博朋克 HUD（移动）（Cyberpunk Mobile HUD）
- **视觉特征**：极暗蓝黑屏面覆盖细密 CRT 扫描线与网格，关键模块以 clip-path 打造 45° 切角军用黑客 HUD 轮廓；霓虹青与酸品红双色辉光搭配 Orbitron 科幻体与等宽遥测数字，未来感十足。（外观：仅深色（原生））
- **适合场景**：科幻/电竞游戏配套助手、硬件外设控制端、加密安全极客工具、赛博主题互动活动
- **不适合场景**：日间户外通用效率应用、母婴健康与适老化产品、传统稳健型企业服务
- **参考产品 / 网站**：Cyberpunk 2077 Companion、ROG Armoury Crate Mobile、Nothing Glyph Toys
- **Prompt 片段**：`Design a Cyberpunk Mobile HUD interface with tactical decker telemetry: deep #060911 OLED screen with subtle CRT scanlines, 45-degree chamfered polygon corners via clip-path on cards and buttons, neon cyan #00f0ff and acid magenta #ff006e glowing edges, and Orbitron sci-fi headings paired with monospace technical metadata.`

### `bitcoin-defi-mobile` · Web3 / DeFi（Bitcoin DeFi (Mobile)）
- **视觉特征**：深邃黑曜石钱包屏面融入温暖比特币金径向环境光，指标卡采用带金色细边的暗色全息磨砂玻璃，搭配金属金渐变数字、等宽交易时间戳与高质感黄金渐变主操作按钮，专业奢华。（外观：仅深色（原生））
- **适合场景**：加密资产钱包、DeFi 交易与质押看板、Web3 资产管理工具、数字藏品金库 App
- **不适合场景**：公益教育与校园产品、清新田园风生活方式 App、需要极简无装饰的纯文本工具
- **参考产品 / 网站**：Coinbase Wallet、Phantom Mobile、Ledger Live、Strike App
- **Prompt 片段**：`Design a Bitcoin DeFi Mobile wallet UI: obsidian #0a0b0f screen illuminated by a warm Bitcoin-gold #f7931a radial aura, dark frosted holographic cards with subtle golden 1px rims, bold metallic gold gradient hero metrics and primary button (linear-gradient #ffb347 to #f7931a), and precision monospace financial readouts.`

### `claymorphism-mobile` · 黏土风（移动）（Claymorphism (Mobile)）
- **视觉特征**：柔和粉蓝棉花糖渐变背景中托起饱满白色硅胶机身，内部采用浅蓝、薄荷绿、蜜桃橙等 16–20px 大圆角充气感卡片，每块兼具白色内高光与彩色外投影，搭配圆润 Fredoka 字体软萌亲和。（外观：仅浅色（原生））
- **适合场景**：习惯养成与打卡 App、萌趣社交与虚拟宠物、儿童启蒙教育、轻休闲益智产品
- **不适合场景**：严肃 B2B 企业后台、高频专业金融行情端、高密度文字新闻与法务文档工具
- **参考产品 / 网站**：Finch Self Care、SleepTown、Duolingo 3D Widgets、Headspace Playful
- **Prompt 片段**：`Design a Claymorphism mobile UI with soft candy-silicone tactility: cotton-candy pastel gradient backdrop framing a puffy rounded phone viewport, inflated 16–20px pastel cards (baby blue, mint, peach, pink) with double glossy inner-white highlights and soft colored outer clay shadows, and bubbly rounded Fredoka typography.`

### `sketch-hand-drawn` · 手绘草图（Sketch Hand-Drawn (Mobile)）
- **视觉特征**：软木牛皮纸桌面上呈现带点阵与横线的米黄笔记本屏面，所有容器采用不规则抖动圆角墨水线与偏移铅笔投影；搭配手写体 Kalam、红笔手圈激活项及带半透明胶带条的微倾明黄便利贴。（外观：仅浅色（原生））
- **适合场景**：创意手账与灵感收集 App、设计头脑风暴白板、独立绘本与播客、轻松趣味日记工具
- **不适合场景**：严格数据合规的银行金融客户端、精密工业仪表盘、追求冷峻现代感的硬件控屏
- **参考产品 / 网站**：Excalidraw Mobile、Paper by WeTransfer、Goodnotes Sketch、Notion Faces
- **Prompt 片段**：`Design a Sketch Hand-Drawn mobile UI styled like a pocket notebook: cream #fdfaf0 dot-grid and lined sketchbook screen over a kraft #e5dcc5 backdrop, organic wobbly hand-inked border-radius outlines with offset pencil shadows, Kalam handwriting typography, highlighter status tags, and a slightly rotated #fef08a sticky-note quote pinned with a translucent masking-tape strip.`

### `neumorphism-mobile` · 新拟态（移动）（Neumorphism (Mobile)）
- **视觉特征**：背景与屏面统一采用无缝冷灰陶瓷色（暗色模式为深炭陶瓷），通过明暗双方向柔和投影雕琢出物理凸起卡片按钮与凹陷内嵌输入框及引用槽，仅以克制蓝光圆点标识激活态，触感细腻。（外观：支持亮 / 暗切换）
- **适合场景**：智能家居温控与音响旋钮面板、极简冥想计时器、车载与物联网硬件配套控制 App
- **不适合场景**：无障碍高对比度强制场景、大信息量复杂多层级报表、强视觉促销导购页面
- **参考产品 / 网站**：Tesla App Controls、HomeKit Tactile Concepts、Nothing Ear Equalizer、Braun Audio UI
- **Prompt 片段**：`Design a Neumorphism mobile UI with seamless ceramic soft-UI depth supporting both light (#e3e8f0) and dark (#22262f) modes: monochromatic surface seamlessly matching the backdrop, dual-direction soft outer shadows for extruded cards and buttons, recessed inner dual shadows for the input well and quote container, and muted blue (#3b82f6) active indicator dots.`
