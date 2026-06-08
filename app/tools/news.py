"""News search tool: mock database of 30 articles (Chinese + English)."""

NEWS_ARTICLES: list[dict] = [
    {"title": "OpenAI Launches GPT-5 with Breakthrough Reasoning Abilities", "source": "TechCrunch", "date": "2026-06-07", "summary": "OpenAI released GPT-5, featuring major improvements in multi-step reasoning and code generation, outperforming all prior models on standardized benchmarks.", "url": "https://techcrunch.com/2026/06/07/openai-gpt5"},
    {"title": "Google DeepMind's AlphaFold 3 Predicts Protein Interactions with Unprecedented Accuracy", "source": "Reuters", "date": "2026-06-06", "summary": "AlphaFold 3 extends beyond protein folding to predict how proteins interact with DNA, RNA, and small molecules, accelerating drug discovery.", "url": "https://reuters.com/technology/alphafold3-2026-06-06"},
    {"title": "Tesla Optimus Robots Begin Factory Operations at Fremont Plant", "source": "Bloomberg", "date": "2026-06-05", "summary": "Tesla deployed 50 Optimus humanoid robots on its Fremont assembly lines, handling repetitive tasks and reducing manual labor by 15%.", "url": "https://bloomberg.com/news/tesla-optimus-factory-2026"},
    {"title": "Global Carbon Emissions Decline 3% as Renewable Energy Capacity Doubles", "source": "BBC", "date": "2026-06-07", "summary": "Clean energy investment reached $2.8 trillion in 2026, with solar and wind accounting for 45% of global electricity generation.", "url": "https://bbc.com/news/climate-emissions-2026"},
    {"title": "Apple Vision Pro 2 Sells 5 Million Units in First Month", "source": "The Verge", "date": "2026-06-04", "summary": "The second-generation Vision Pro headset, now 30% lighter and featuring eye-tracking improvements, surpasses its predecessor's total sales in four weeks.", "url": "https://theverge.com/apple-vision-pro-2-sales"},
    {"title": "SpaceX Starship Completes First Mars Cargo Mission Simulation", "source": "Reuters", "date": "2026-06-03", "summary": "SpaceX successfully completed a 6-month simulated cargo mission to Mars using Starship, validating life support and propulsion systems for crewed flights.", "url": "https://reuters.com/spacex-starship-mars-2026"},
    {"title": "EU Passes Comprehensive AI Regulation Framework with Strict Penalties", "source": "BBC", "date": "2026-06-05", "summary": "The European Union enacted its AI Act, requiring transparency, risk assessments, and human oversight for high-risk AI systems, with fines up to 7% of global revenue.", "url": "https://bbc.com/news/eu-ai-regulation-2026"},
    {"title": "GitHub Reports 200 Million Developers on Platform, AI Copilot Adoption at 60%", "source": "TechCrunch", "date": "2026-06-06", "summary": "GitHub crossed 200M developer accounts, with GitHub Copilot used by 60% of active developers, generating AI-assisted code for over 40% of new repositories.", "url": "https://techcrunch.com/github-200m-copilot-2026"},
    {"title": "Quantum Computing Startup IonQ Achieves 1000-Qubit Milestone", "source": "Bloomberg", "date": "2026-06-02", "summary": "IonQ demonstrated a 1000-qubit quantum processor with error rates below 0.1%, marking a significant step toward commercially viable quantum computing.", "url": "https://bloomberg.com/ionq-1000-qubit-2026"},
    {"title": "World Health Organization Declares End to Global Obesity Epidemic", "source": "BBC", "date": "2026-06-01", "summary": "Following a decade of public health interventions and new GLP-1 drug availability, global obesity rates have declined 25% since their 2024 peak.", "url": "https://bbc.com/health/obesity-decline-2026"},
    {"title": "NVIDIA Blackwell Ultra GPU Powers Next Generation of AI Data Centers", "source": "The Verge", "date": "2026-06-07", "summary": "NVIDIA's Blackwell Ultra GPU delivers 4x the AI training throughput of H100, with major cloud providers committing $200B to build next-gen AI data centers.", "url": "https://theverge.com/nvidia-blackwell-ultra-2026"},
    {"title": "FIFA World Cup 2026 Preparations: AI-Powered Refereeing System Debuts", "source": "Reuters", "date": "2026-06-04", "summary": "The 2026 World Cup will feature an AI-powered offside detection system with millimeter precision, reducing VAR review times to under 5 seconds.", "url": "https://reuters.com/sports/world-cup-ai-ref-2026"},
    {"title": "中国自主研发大模型突破十万亿参数，性能比肩GPT-5", "source": "新华社", "date": "2026-06-07", "summary": "国产大模型在多项评测中达到国际领先水平，已应用于智能制造、医疗诊断、金融风控等领域，推动AI产业快速发展。", "url": "https://xinhuanet.com/tech/ai-model-2026"},
    {"title": "人工智能赋能新能源汽车：自动驾驶事故率降低80%", "source": "36氪", "date": "2026-06-06", "summary": "2026年中国新能源汽车销量突破1800万辆，L4级自动驾驶渗透率达35%，AI视觉系统将交通事故率降至历史新低。", "url": "https://36kr.com/new-energy-ai-2026"},
    {"title": "字节跳动推出AI编程助手，月活开发者超500万", "source": "TechNode", "date": "2026-06-05", "summary": "字节跳动发布AI编程助手ByteCode，支持30种编程语言，提供实时代码补全、Bug检测和重构建议，在中文开发者社区引起广泛关注。", "url": "https://technode.com/bytedance-ai-coding-2026"},
    {"title": "全球芯片供应链重塑：东南亚成半导体制造新中心", "source": "财新", "date": "2026-06-04", "summary": "受地缘政治影响，台积电、三星、英特尔在越南、马来西亚、印度投资建厂，东南亚芯片产能占全球比重从8%升至22%。", "url": "https://caixin.com/chip-supply-chain-2026"},
    {"title": "量子计算商用元年：银行、药企率先部署量子优化系统", "source": "InfoQ", "date": "2026-06-03", "summary": "摩根大通和辉瑞成为首批部署量子计算机的企业用户，用于投资组合优化和分子模拟，计算效率提升100-1000倍。", "url": "https://infoq.cn/quantum-computing-commercial-2026"},
    {"title": "元宇宙概念回暖：Apple Vision Pro 2 带动空间计算生态爆发", "source": "TechNode", "date": "2026-06-02", "summary": "Vision Pro 2销量超预期，带动空间计算应用生态快速发展，预计2027年全球空间计算市场规模达5000亿美元。", "url": "https://technode.com/spatial-computing-2026"},
    {"title": "网络安全威胁升级：AI生成式钓鱼攻击增长300%", "source": "InfoQ", "date": "2026-06-01", "summary": "2026年上半年AI生成的钓鱼邮件和深度伪造语音攻击激增300%，传统安全方案检出率不足40%，零信任架构成为企业标配。", "url": "https://infoq.cn/ai-phishing-attacks-2026"},
    {"title": "数据中心绿色转型：液冷与核聚变供电方案进入试点阶段", "source": "36氪", "date": "2026-05-30", "summary": "阿里云和腾讯云启动液冷+小型核聚变供电试点项目，目标将PUE降至1.05以下，年省电费超百亿元。", "url": "https://36kr.com/green-data-center-2026"},
    {"title": "Open Source AI Models Gain Traction in Enterprise: Meta Llama 4 Leads Adoption", "source": "TechCrunch", "date": "2026-06-05", "summary": "Meta's Llama 4 with 405B parameters has been downloaded 50M times, with 40% of Fortune 500 companies using it in production for internal tools.", "url": "https://techcrunch.com/llama4-enterprise-2026"},
    {"title": "Brain-Computer Interface: Neuralink Patient Uses Thought to Control Smart Home", "source": "The Verge", "date": "2026-06-03", "summary": "A Neuralink patient demonstrated controlling lights, temperature, and entertainment systems by thought alone, achieving 99% accuracy in 3 months of training.", "url": "https://theverge.com/neuralink-smart-home-2026"},
    {"title": "China's Tiangong Space Station Completes Expansion with New Science Module", "source": "新华社", "date": "2026-06-02", "summary": "中国天宫空间站成功对接第三扩展舱段，可容纳6名航天员长期驻留，新增空间生物学、微重力物理等8个实验机柜。", "url": "https://xinhuanet.com/tiangong-expansion-2026"},
    {"title": "Global Electric Vehicle Sales Surpass 50 Million Units Annually", "source": "Bloomberg", "date": "2026-06-01", "summary": "EV sales hit 50M globally in 2026, representing 40% of all new car sales. China leads at 60% EV penetration, followed by Europe at 45%, US at 30%.", "url": "https://bloomberg.com/ev-sales-50m-2026"},
    {"title": "CRISPR 3.0 Gene Therapy Cures Sickle Cell Disease in Phase 3 Trial", "source": "BBC", "date": "2026-05-31", "summary": "A new CRISPR-based therapy achieved 97% cure rate for sickle cell disease with a single treatment, with no serious side effects reported in the 2000-patient trial.", "url": "https://bbc.com/health/crispr-sickle-cell-2026"},
    {"title": "Python 4.0 Released with Native JIT Compiler, 3x Performance Boost", "source": "InfoQ", "date": "2026-05-30", "summary": "Python 4.0 introduces a built-in JIT compiler, optional static typing, and async-native I/O, making it competitive with Go and Node.js for server-side applications.", "url": "https://infoq.cn/python-4-0-release-2026"},
    {"title": "Amazon Acquires Autonomous Drone Delivery Network for $12 Billion", "source": "Reuters", "date": "2026-05-29", "summary": "Amazon purchased a fleet of 50,000 autonomous delivery drones, promising 30-minute delivery for 80% of Prime orders in top 50 US metropolitan areas.", "url": "https://reuters.com/amazon-drone-acquisition-2026"},
    {"title": "日本研发新型固态电池：续航2000公里，充电仅需10分钟", "source": "36氪", "date": "2026-05-28", "summary": "丰田与松下联合研发的固态电池电芯能量密度达800Wh/kg，已进入量产验证阶段，预计2027年搭载于量产车型。", "url": "https://36kr.com/solid-state-battery-japan-2026"},
    {"title": "WeChat Launches AI Personal Assistant with 100M Daily Active Users", "source": "TechNode", "date": "2026-05-27", "summary": "微信内置AI助手上线3个月日活破亿，集成聊天、支付、出行等200+生态能力，支持语音和文字多模态交互。", "url": "https://technode.com/wechat-ai-assistant-2026"},
    {"title": "Climate Tech Boom: Carbon Capture Startups Raise $15 Billion in Q1 2026", "source": "Bloomberg", "date": "2026-05-26", "summary": "Direct air capture and carbon mineralization startups attracted record investment, driven by corporate net-zero commitments and new carbon credit markets.", "url": "https://bloomberg.com/climate-tech-funding-2026"},
]


def search_news(keyword: str, limit: int = 10, source: str | None = None) -> dict:
    keyword_lower = keyword.strip().lower()
    if not keyword_lower:
        return {"status": "error", "message": "Keyword must not be empty"}

    results: list[dict] = []
    source_lower = source.strip().lower() if source else None

    for article in NEWS_ARTICLES:
        searchable = (article["title"] + " " + article["summary"]).lower()
        if keyword_lower in searchable:
            if source_lower and source_lower not in article["source"].lower():
                continue
            results.append(article)

    if not results:
        return {
            "status": "success",
            "articles": [],
            "count": 0,
            "keyword": keyword.strip(),
            "message": f"No articles found for '{keyword.strip()}'",
        }

    results = results[:max(1, min(limit, 50))]
    return {
        "status": "success",
        "articles": results,
        "count": len(results),
        "keyword": keyword.strip(),
    }
