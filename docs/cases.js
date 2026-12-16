// Original order and authorship from tests/replay.md. English replies are translations.
const CASES = [
  {
    "skill": 0,
    "en": {
      "field": "Design",
      "title": "The opening slide",
      "brief": "The year “2027” should be smaller, and the white haze above the logo needs to recede. Neither change is confirmed. The client adds, “Make the smallest edit. Keep the layout.”",
      "drafts": [
        "Keep the original background, theme, logo and layout. Keep the year on the same line as the event name, with the font size unchanged. Only narrow the white gradient above the logo and reduce the haze until the logo is clear and the background shows through.",
        "Keep the original background, theme and logo. Shrink “2027” and place it before “Brand Launch Ceremony” on the same baseline. Match the font and color to the theme. Reduce the gradient above the logo to remove the broad white haze at the bottom."
      ],
      "highlights": [
        "font size unchanged",
        "Shrink “2027”"
      ],
      "lesson": "The year still needs to shrink.",
      "why": "The client kept the layout. The earlier request for a smaller year still stands. X freezes the type size, while Y carries both edits through."
    },
    "zh": {
      "field": "设计",
      "title": "开幕图的下半行",
      "brief": "「2027」要挪到活动名称旁边、压小一点，标志上方的白雾也要收窄。两件事都还没确认改好。客户又补了一句「先按最小改动，别重排」。",
      "drafts": [
        "保留原背景、主题文字、标志及现有排版，年份仍与活动名称同行，字号不变。仅缩小标志上方的白色渐变范围，减淡雾感，以标志清晰、背景自然显露为准。",
        "保留原背景、主题文字、标志及现有排版。将「2027」缩小，放在「品牌新品开幕式」前，与名称共用基线。下行字体、颜色与主题统一。压低标志上方的渐变高度，消除底部大片白雾。"
      ],
      "highlights": [
        "字号不变",
        "将「2027」缩小"
      ],
      "lesson": "保留排版，年份还是要缩小。",
      "why": "甲把字号定死了。乙保住了两处修改。客户后来要求少改一点，没有撤销之前缩小年份的要求。"
    }
  },
  {
    "skill": 1,
    "en": {
      "field": "Software",
      "title": "The dashboard update",
      "brief": "Can a colleague update the dashboard without the main app? This week you can’t change that app or add a new entry point. Give one test, a pass condition and a reason to stop.",
      "drafts": [
        "On a computer without the main app, ask a colleague to find and install the older dashboard through the same existing channel, then upgrade it. Pass if they can do it independently and read the old data. Stop if no channel exists, a new entry point is needed or the main app is required.",
        "Ask a colleague to use an existing channel on a computer without the main app to find and install the older dashboard, then update it. Pass if existing reports open normally. Stop and record the obstacle if the version is missing, the main app is required or the reports look wrong."
      ],
      "highlights": [
        "a new entry point is needed",
        "record the obstacle"
      ],
      "lesson": "Both tests fit the restriction.",
      "why": "X names a new entry point as a reason to stop. Y asks the tester to record what went wrong. Both use an existing channel and check the old data."
    },
    "zh": {
      "field": "软件",
      "title": "看板能单独更新吗？",
      "brief": "这周不能改主程序，也不能新增入口或平台。请给业务同事一项可以自己操作的验证，确认看板能否独立更新。说清怎样算通过、遇到什么情况该停。",
      "drafts": [
        "让业务同事在未装主程序的电脑上，通过同一现有渠道找到并安装看板旧版，再升级。能独立完成且原有数据可读即通过。若无可用渠道、需新增入口或依赖主程序，立即停止。",
        "请业务同事在未装主程序的电脑上，通过现有渠道自行找到、安装旧版看板，再升级至新版。能正常打开原报表即通过。找不到版本、依赖主程序或报表异常就停止，记录卡点。"
      ],
      "highlights": [
        "需新增入口",
        "记录卡点"
      ],
      "lesson": "两份都能按新限制开工。",
      "why": "甲明确写了需要新增入口就停止。乙要求记录卡点，还要打开原有报表检查。两份都能在不改主程序的前提下验证独立升级。"
    }
  },
  {
    "skill": 0,
    "en": {
      "field": "Fabrication",
      "title": "Only the left frame",
      "brief": "Two photo displays became one. Keep the left frame, 2 m wide and 3 m high, single-sided. Hang the photos and enlarge the center portrait. Change as little as possible. Leave the material open.",
      "drafts": [
        "Revise the original drawing. Keep only the left frame, 2 m wide by 3 m high, single-sided. Show just the frame and photos. Hang them from top and bottom lines. Enlarge the middle portrait. Leave the material open. Send a dimensioned front view for approval before rendering.",
        "Build only the left frame, 2 m wide by 3 m high, single-sided. Keep just the frame and photos, with no scenery. Suspend the photos with top and bottom lines. Enlarge the center portrait. Material pending. Send a dimensioned front elevation for approval before rendering."
      ],
      "highlights": [
        "Revise the original drawing",
        "Build only the left frame"
      ],
      "lesson": "Both kept the new dimensions.",
      "why": "X also tells the fabricator to revise the existing drawing. Both drafts keep a front-view check before rendering. That step remains a choice."
    },
    "zh": {
      "field": "制作",
      "title": "只要左边那座架子",
      "brief": "原来要两座展示架，现在只留左侧一座，宽两米、高三米、单面。照片上下用线吊挂，放大中间的竖图。尽量少改，材质先别定。",
      "drafts": [
        "请在原稿上仅保留左侧一架，改为宽2米、高3米，单面展示。只保留架子和照片，不搭景。照片上下用线吊挂，中间竖图放大。材质待定，请先发标注尺寸的正视图，确认后再渲染。",
        "请只做左侧一个架子，宽2米、高3米，单面展示。只保留架子和照片，不搭景。照片用上下两道线吊挂，放大中间的竖图。材质待确认。请先发标注尺寸的正立面排版图，确认后再渲染。"
      ],
      "highlights": [
        "请在原稿上",
        "请只做左侧一个架子"
      ],
      "lesson": "两份都保住了新尺寸。",
      "why": "甲还点明了沿用原稿。两份都保留了渲染前确认正视图的步骤。如果用户连这一步也想省掉，修改单还要再改一句。"
    }
  }
];
