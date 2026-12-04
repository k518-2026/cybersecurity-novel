import os
import re
import glob
import shutil
import html

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_DIR = os.path.join(BASE_DIR, "content")
DOCS_DIR = os.path.join(BASE_DIR, "docs")
STORIES_DIR = os.path.join(DOCS_DIR, "stories")
IMAGES_DIR = os.path.join(DOCS_DIR, "assets", "images")

os.makedirs(STORIES_DIR, exist_ok=True)
os.makedirs(IMAGES_DIR, exist_ok=True)

# Copy all images
for p in glob.glob(os.path.join(CONTENT_DIR, "figures", "*.png")):
    shutil.copy2(p, IMAGES_DIR)
for p in glob.glob(os.path.join(CONTENT_DIR, "illustrations", "*.png")):
    shutil.copy2(p, IMAGES_DIR)

episodes = [
    {
        "num": 1,
        "id": "ep01",
        "title": "秘密の合言葉と見えない壁 〜パスワード認証と多要素認証の仕組み〜",
        "theme": "認証の3要素（知識・所持・生体）、多要素認証（MFA）、アカウントリスト攻撃",
        "md_file": "2026-10-23_ep01_passwords_and_authentication.md",
        "illust": "ep01_4koma.png",
        "figure": "fig01_mfa_principles.png"
    },
    {
        "num": 2,
        "id": "ep02",
        "title": "偽りの手紙と本物の目印 〜フィッシング詐欺の見抜き方とURLの秘密〜",
        "theme": "スミッシング、ソーシャルエンジニアリング、URL階層構造、電子証明書（HTTPS）の真実",
        "md_file": "2026-10-23_ep02_phishing_and_social_engineering.md",
        "illust": "ep02_4koma.png",
        "figure": "fig02_phishing_domain_structure.png"
    },
    {
        "num": 3,
        "id": "ep03",
        "title": "街角の電波は誰のもの？ 〜公衆無線LANの危険性と通信の暗号化（HTTPS）〜",
        "theme": "フリーWi-Fi、盗聴と中間者攻撃（MitM）、TLS暗号化トンネル、VPN",
        "md_file": "2026-10-23_ep03_free_wifi_and_encryption.md",
        "illust": "ep03_4koma.png",
        "figure": "fig03_wifi_mitm_encryption_tunnel.png"
    },
    {
        "num": 4,
        "id": "ep04",
        "title": "忍び寄るトロイの木馬 〜マルウェアの種類とソフトウェア更新の真実〜",
        "theme": "マルウェア4分類（ウイルス・ワーム・トロイ・ランサムウェア）、脆弱性とパッチ適用",
        "md_file": "2026-10-23_ep04_malware_and_vulnerabilities.md",
        "illust": "ep04_4koma.png",
        "figure": "fig04_malware_vulnerability_patch.png"
    },
    {
        "num": 5,
        "id": "ep05",
        "title": "三つの宝玉を守る城壁 〜情報セキュリティの3大要素（CIA）と多層防御〜",
        "theme": "CIA（機密性・完全性・可用性）、DDoS攻撃、多層防御の同心円モデル",
        "md_file": "2026-10-23_ep05_cia_triad_and_defense_in_depth.md",
        "illust": "ep05_4koma.png",
        "figure": "fig05_cia_and_defense_in_depth.png"
    },
    {
        "num": 6,
        "id": "ep06",
        "title": "データベースの合言葉と呪文の罠 〜SQLインジェクションと安全なプログラミング〜",
        "theme": "SQLインジェクション攻撃、文字列連結の脆弱性、プレースホルダ（バインド機構）",
        "md_file": "2026-10-23_ep06_sql_injection_and_web_security.md",
        "illust": "ep06_4koma.png",
        "figure": "fig06_sql_injection_defense.png"
    },
    {
        "num": 7,
        "id": "ep07",
        "title": "割れない南京錠と魔法の印鑑 〜公開鍵暗号とデジタル署名の数理〜",
        "theme": "鍵配送問題、公開鍵暗号の鍵ペア、デジタル署名（電子署名）、SHA-256ハッシュ関数",
        "md_file": "2026-10-23_ep07_cryptography_and_digital_signatures.md",
        "illust": "ep07_4koma.png",
        "figure": "fig07_digital_signature_pki.png"
    },
    {
        "num": 8,
        "id": "ep08",
        "title": "パスワードを捨てる日 〜生体認証とパスキー（FIDO2）が拓く未来〜",
        "theme": "パスキー（Passkey）、FIDO2 / WebAuthn、公開鍵認証、Secure Enclave、パスワードレス認証",
        "md_file": "2026-10-24_ep08_passkey_and_fido2_passwordless.md",
        "illust": "ep08_4koma.png",
        "figure": "fig08_passkey_fido2_architecture.png"
    },
    {
        "num": 9,
        "id": "ep09",
        "title": "見えない鎖の綻び 〜サプライチェーン攻撃とソフトウェアの原材料表示（SBOM）〜",
        "theme": "サプライチェーン攻撃、委託先経由侵入、オープンソース汚染、SBOM（ソフトウェア部品構成表）",
        "md_file": "2026-10-24_ep09_supply_chain_attack_and_sbom.md",
        "illust": "ep09_4koma.png",
        "figure": "fig09_supply_chain_sbom.png"
    },
    {
        "num": 10,
        "id": "ep10",
        "title": "ゼロの日を越える翼 〜ゼロデイ脆弱性と世界を守るホワイトハッカー〜",
        "theme": "ゼロデイ攻撃（0-day）、協調的脆弱性開示（CVD）、CVE番号、米CISA KEVカタログ、倫理的ハッカー",
        "md_file": "2026-10-24_ep10_zero_day_and_white_hackers.md",
        "illust": "ep10_4koma.png",
        "figure": "fig10_zero_day_coordinated_disclosure.png"
    },
    {
        "num": 11,
        "id": "ep11",
        "title": "砂浜の足跡と電子の鑑識官 〜デジタル・フォレンジックと不正アクセス禁止法〜",
        "theme": "デジタル・フォレンジック、ライトブロッカー、ハッシュ値照合、不正アクセス禁止法、サイバー警察・CSIRT",
        "md_file": "2026-10-24_ep11_digital_forensics_and_cyber_law.md",
        "illust": "ep11_4koma.png",
        "figure": "fig11_digital_forensics_law.png"
    },
    {
        "num": 12,
        "id": "ep12",
        "title": "世界を繋ぐバケツリレー 〜家庭・学校のLAN、ルーターとDNSの秘密〜",
        "theme": "LANとWAN、プライベートIPとグローバルIP、ルーター（NAT/NAPT）、DNS名前解決、初期ファイアウォール",
        "md_file": "2026-10-24_ep12_lan_routers_and_dns_basics.md",
        "illust": "ep12_4koma.png",
        "figure": "fig12_lan_router_dns.png"
    },
    {
        "num": 13,
        "id": "ep13",
        "title": "旗を掲げる守護者たち 〜サイバーセキュリティ競技（CTF）と未来への扉〜",
        "theme": "CTF（Capture The Flag）競技、5大ジャンル（Web, Crypto, Reversing, Forensics, Pwn）、大学情報学部進路、CISO",
        "md_file": "2026-10-24_ep13_ctf_competition_and_future_careers.md",
        "illust": "ep13_4koma.png",
        "figure": "fig13_ctf_and_careers.png"
    },
    {
        "num": 14,
        "id": "ep14",
        "title": "見えない空の保管庫 〜クラウドセキュリティと責任共有モデル〜",
        "theme": "クラウドサービス（IaaS/PaaS/SaaS）、責任共有モデル、IAM最小権限の原則、公開バケット設定ミス防止",
        "md_file": "2026-10-24_ep14_cloud_security_and_shared_responsibility.md",
        "illust": "ep14_4koma.png",
        "figure": "fig14_cloud_shared_responsibility.png"
    },
    {
        "num": 15,
        "id": "ep15",
        "title": "知性をまとう盾と矛 〜人工知能（AI）の悪用脅威と防衛の未来（第1部 完結）〜",
        "theme": "AI時代の脅威（プロンプト注入・ディープフェイク・データ汚染） vs AI自律防御、人間の倫理と知性、第1部堂々完結",
        "md_file": "2026-10-24_ep15_ai_security_and_future_frontiers.md",
        "illust": "ep15_4koma.png",
        "figure": "fig15_ai_security_deepfake.png"
    },
    {
        "num": 16,
        "id": "ep16",
        "title": "街角の監視者たち 〜スマート家電の隙と見えないボットネット〜",
        "theme": "第2部開幕、IoT初期パスワード放置、Miraiボットネット、NOTICEプロジェクト、VLANセグメント分離",
        "md_file": "2026-10-26_ep16_iot_security_and_default_passwords.md",
        "illust": "ep16_4koma.png",
        "figure": "fig16_iot_security_mirai.png"
    },
    {
        "num": 17,
        "id": "ep17",
        "title": "城壁のない砦 〜ゼロトラストと「決して信頼しない」約束〜",
        "theme": "境界型防御の破綻、内部横展開（ラテラルムーブメント）、NIST SP 800-207ゼロトラスト原則、マイクロセグメンテーション",
        "md_file": "2026-10-26_ep17_zero_trust_and_perimeter_defense.md",
        "illust": "ep17_4koma.png",
        "figure": "fig17_zero_trust_architecture.png"
    },
    {
        "num": 18,
        "id": "ep18",
        "title": "基板の上の囁き 〜物理端子ハッキングと差分電力解析の罠〜",
        "theme": "物理デバッグ端子（UART/JTAG）、Root権限奪取、サイドチャネル攻撃（差分電力解析 DPA）、セキュアブート",
        "md_file": "2026-10-26_ep18_hardware_hacking_and_side_channel.md",
        "illust": "ep18_4koma.png",
        "figure": "fig18_hardware_and_side_channel.png"
    },
    {
        "num": 19,
        "id": "ep19",
        "title": "秘密を明かさぬ計算 〜完全準同型暗号と差分プライバシーの魔法〜",
        "theme": "プライバシー強化技術（PETs）、完全準同型暗号（FHE：暗号化したまま演算）、差分プライバシー（DP）、秘密計算",
        "md_file": "2026-10-26_ep19_privacy_enhancing_technologies.md",
        "illust": "ep19_4koma.png",
        "figure": "fig19_privacy_enhancing_tech.png"
    },
    {
        "num": 20,
        "id": "ep20",
        "title": "走るネットワークと灯火の防衛 〜制御システム（OT）と自動車セキュリティ〜",
        "theme": "第2部前半完結、産業制御システム（OT/SCADA）可用性最優先、コネクテッドカー（CANバス）、国連UN-R155、SecOC",
        "md_file": "2026-10-26_ep20_ot_scada_and_automotive_security.md",
        "illust": "ep20_4koma.png",
        "figure": "fig20_ot_scada_automotive.png"
    },
    {
        "num": 21,
        "id": "ep21",
        "title": "甘い偽指の衝撃 〜松本論文「グミ指」と生体検知（Liveness Detection）〜",
        "theme": "横浜国大SPIRAL松本勉教授、グミ指（人工指）による生体認証突破、生体情報Revoke不能性、Liveness Detection（PAD）、ISO/IEC 30107",
        "md_file": "2026-10-27_ep21_gummy_finger_and_liveness_detection.md",
        "illust": "ep21_4koma.png",
        "figure": "fig21_gummy_finger_liveness.png"
    },
    {
        "num": 22,
        "id": "ep22",
        "title": "蜜壺が暴く暗黒生態系 〜吉岡研「IoTPOT」とIoTマルウェアの進化〜",
        "theme": "横浜国大SPIRAL吉岡克成教授、IoTPOT、異種CPUアーキテクチャ（ARM/MIPS）サンドボックス、IoTマルウェア生態系解明、脅威インテリジェンス",
        "md_file": "2026-10-27_ep22_iotpot_and_iot_malware_ecosystem.md",
        "illust": "ep22_4koma.png",
        "figure": "fig22_iotpot_threat_intelligence.png"
    },
    {
        "num": 23,
        "id": "ep23",
        "title": "闇夜の反射鏡を砕け 〜ダークネットとDNSアンプ攻撃事前観測〜",
        "theme": "横浜国大SPIRAL牧田大佑准教授・吉岡克成教授、情報処理学会特選論文、DNSアンプDDoS、UDP送信元IP偽装、ダークネット事前探索スキャン相関分析",
        "md_file": "2026-10-27_ep23_darknet_and_dns_amplification_prevention.md",
        "illust": "ep23_4koma.png",
        "figure": "fig23_darknet_ddos_correlation.png"
    },
    {
        "num": 24,
        "id": "ep24",
        "title": "量子の嵐と格子の盾 〜四方研究室と耐量子計算機暗号数理〜",
        "theme": "横浜国大SPIRAL四方順司教授（NexCrypt）、ショアのアルゴリズム、耐量子計算機暗号（PQC）、格子暗号（ML-KEM/ML-DSA）、HNDL脅威、匿名同報認証、集約MAC",
        "md_file": "2026-10-27_ep24_pqc_lattice_cryptography_shikata_lab.md",
        "illust": "ep24_4koma.png",
        "figure": "fig24_pqc_lattice_shikata.png"
    },
    {
        "num": 25,
        "id": "ep25",
        "title": "賢者の檻と化かす影 〜LLMが暴くサンドボックス回避の迷宮〜",
        "theme": "横浜国大SPIRAL伊藤曜助教・吉岡克成教授、CSS 2025 ICSS研究賞、マルウェアのサンドボックス検出・環境擬態（Evasion）、LLMによる設定アーティファクト自動探索・自律的耐性強化",
        "md_file": "2026-10-27_ep25_llm_sandbox_evasion_robustness_spiral.md",
        "illust": "ep25_4koma.png",
        "figure": "fig25_llm_sandbox_spiral.png"
    },
    {
        "num": 26,
        "id": "ep26",
        "title": "身代金ビジネスの暗雲 〜LockBit 3.0の脅迫ライフサイクルと国際捜査の追跡〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・インミンパパ特任准教授、RAID 2025、LockBit 3.0、RaaS、二重脅迫（DLS）、Tor交渉ログ追跡、国際捜査Operation Cronosへの対抗動態、サイバー犯罪学",
        "md_file": "2026-10-29_ep26_lockbit_extortion_lifecycle.md",
        "illust": "ep26_4koma.png",
        "figure": "fig26_lockbit_extortion_lifecycle.png"
    },
    {
        "num": 27,
        "id": "ep27",
        "title": "届かぬ警告と目覚める砦 〜大規模IoT診断サービス「Am I Infected?」の真実〜",
        "theme": "横浜国大SPIRAL佐々木貴之准教授・吉岡克成教授・松本勉上席特別教授、USENIX Security 2025、「Am I Infected?」、NOTICE、ヒューマンファクター（難解UI・パッチ手順・EOL）、Secure-by-Design",
        "md_file": "2026-10-29_ep27_iot_diagnostic_human_factors.md",
        "illust": "ep27_4koma.png",
        "figure": "fig27_iot_diagnostic_human_factors.png"
    },
    {
        "num": 28,
        "id": "ep28",
        "title": "潜む裏口と社会インフラの防壁 〜制御システム遠隔管理機器の死角を暴け〜",
        "theme": "横浜国大SPIRAL佐々木貴之准教授・吉岡克成教授・松本勉上席特別教授、IEEE S&P 2022、重要インフラ遠隔管理WebUIゲートウェイ露見、従来ICSスキャンの死角、13件のゼロデイ、責任ある開示（58%是正）",
        "md_file": "2026-10-29_ep28_exposed_ics_gateways.md",
        "illust": "ep28_4koma.png",
        "figure": "fig28_exposed_ics_gateways.png"
    },
    {
        "num": 29,
        "id": "ep29",
        "title": "悪のIoTを浄化せよ 〜ISP隔離砦（Walled Garden）とMirai駆除の真実〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・松本勉上席特別教授、NDSS 2019 Distinguished Paper Award（最優秀論文賞）、Mirai除染実験、実網RCT、メール効果ゼロ vs Walled Garden隔離（14日で92%駆除）",
        "md_file": "2026-10-29_ep29_isp_walled_garden_mirai.md",
        "illust": "ep29_4koma.png",
        "figure": "fig29_isp_walled_garden_mirai.png"
    },
    {
        "num": 30,
        "id": "ep30",
        "title": "消えゆく足跡と鎖の記憶 〜DeFiトークン詐欺とオン・オフチェーン統合インテリジェンス〜",
        "theme": "横浜国大SPIRALインミンパパ特任准教授・吉岡克成教授、NDSS MADWeb 2025、DeFiトークン詐欺・Rug Pull、オンチェーン×オフチェーン統合、DeFiIntelデータセット（3.2万トークン×55万データ）",
        "md_file": "2026-10-29_ep30_defiintel_token_scam.md",
        "illust": "ep30_4koma.png",
        "figure": "fig30_defiintel_token_scam.png"
    },
    {
        "num": 31,
        "id": "ep31",
        "title": "隠された扉と影の合言葉 〜マニュアルにない裏口（バックドア）の真実〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・佐々木貴之准教授・宮本岩麒氏ら、CSS 2025 エシカルプラクティス賞、市販IoT機器のマニュアル非記載Telnet/SSH調査、デバッグ残骸、ハードコード認証",
        "md_file": "2026-10-31_ep31_undocumented_iot_backdoors.md",
        "illust": "ep31_4koma.png",
        "figure": "fig31_undocumented_iot_backdoors.png"
    },
    {
        "num": 32,
        "id": "ep32",
        "title": "星の標識と消費者の砦 〜国家基準「JC-STAR」と安全の証明〜",
        "theme": "横浜国大SPIRAL吉岡克成教授（技術審議委員長）、経産省・IPAの国家IoTセキュリティ適合性評価制度JC-STAR、星ラベル（★1〜★4）、レモンの市場克服、ファームウェアSCA解析",
        "md_file": "2026-10-31_ep32_jcstar_iot_labeling.md",
        "illust": "ep32_4koma.png",
        "figure": "fig32_jcstar_iot_labeling.png"
    },
    {
        "num": 33,
        "id": "ep33",
        "title": "空間を翔ける乱数と量子の極致 〜電波の物理現象で紡ぐ破られない暗号〜",
        "theme": "横浜国大SPIRAL四方順司教授（NexCrypt Lab長）、IEEE Access 2025、物理層セキュリティ（PLS）、電波フェージング・マルチパス秘密鍵生成（SKG）、量子アルゴリズム、情報理論的安全性",
        "md_file": "2026-10-31_ep33_quantum_physical_layer_security.md",
        "illust": "ep33_4koma.png",
        "figure": "fig33_quantum_physical_layer_security.png"
    },
    {
        "num": 34,
        "id": "ep34",
        "title": "潜入の影と倫理の光 〜Telegram犯罪捜査とインフォームド・コンセントのジレンマ〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・インミンパパ特任准教授・久保颯汰氏ら、CSS 2025、Telegram上の人的情報収集（HUMINT）、メンロレポート研究倫理、インフォームド・コンセントのジレンマ、倫理監視LLM",
        "md_file": "2026-11-01_ep34_ethical_humint_telegram.md",
        "illust": "ep34_4koma.png",
        "figure": "fig34_ethical_humint_telegram.png"
    },
    {
        "num": 35,
        "id": "ep35",
        "title": "証明書なき星群と格子の絆 〜耐量子IDベース暗号と群テストの奇跡〜",
        "theme": "横浜国大SPIRAL四方順司教授（NexCrypt Lab長）・佐藤慎悟氏、CANS 2024、超コンパクト耐量子有界共謀IDベース暗号（Compact Post-Quantum BC-IBE）、群テスト数理理論融合、PKI/CRL不要の証明書レス通信",
        "md_file": "2026-11-01_ep35_pqc_identity_based_encryption.md",
        "illust": "ep35_4koma.png",
        "figure": "fig35_pqc_identity_based_encryption.png"
    },
    {
        "num": 36,
        "id": "ep36",
        "title": "千の貌を持つ影と振る舞いの砦 〜生成AIマルウェア変種と動的防御の夜明け〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・インミンパパ特任准教授・松本勉名誉教授ら、ICSS / IEEE DSC 2024、生成AI（LLM）によるポリモーフィック変種量産とAV静的シグネチャ回避、動的挙動検知（振る舞い・EDR）へのパラダイムシフト",
        "md_file": "2026-11-01_ep36_llm_malware_polymorphism.md",
        "illust": "ep36_4koma.png",
        "figure": "fig36_llm_malware_polymorphism.png"
    },
    {
        "num": 37,
        "id": "ep37",
        "title": "巡る古城と消えぬ記憶 〜中古ルーター流通とサポート終了の落とし穴〜",
        "theme": "横浜国大SPIRAL佐々木貴之准教授・吉岡克成教授・新堀寛大氏ら、CSS 2025 学生論文賞、国内主要フリマにおけるサポート終了（EOL）中古ルーター流通、既知脆弱性放置、出品者初期化不徹底による設定残存",
        "md_file": "2026-11-02_ep37_eol_secondhand_routers.md",
        "illust": "ep37_4koma.png",
        "figure": "fig37_eol_secondhand_routers.png"
    },
    {
        "num": 38,
        "id": "ep38",
        "title": "闇市を支える蜘蛛の糸 〜ダークネットの外部依存性とLLMシグネチャ〜",
        "theme": "横浜国大SPIRALインミンパパ特任准教授・吉岡克成教授・内野彰紀氏ら、CSS 2025、ダークネットマーケットの外部第三者サービス依存性調査、Tor Onionの単一障害点（SPOF）、LLMによるDOM自動解析とシグネチャ生成",
        "md_file": "2026-11-02_ep38_darknet_thirdparty_dependencies.md",
        "illust": "ep38_4koma.png",
        "figure": "fig38_darknet_thirdparty_dependencies.png"
    },
    {
        "num": 39,
        "id": "ep39",
        "title": "託された演算と選ばれし証 〜指定評価者付き準同型署名の奇跡〜",
        "theme": "横浜国大SPIRAL四方順司教授（NexCrypt Lab長）・白石和真氏・原啓祐氏ら、IEEE Access 2025、クラウド計算委託における署名破壊ジレンマの克服、指定評価者付き準同型署名（HS-DE）、真正性と機密性の両立",
        "md_file": "2026-11-02_ep39_homomorphic_signature_designated_evaluator.md",
        "illust": "ep39_4koma.png",
        "figure": "fig39_homomorphic_signature_designated_evaluator.png"
    },
    {
        "num": 40,
        "id": "ep40",
        "title": "見えざる牙と夜空の罠 〜ハニーポットと新規エクスプロイト分類の夜明け〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・インミンパパ特任准教授・佐々木貴之准教授・九鬼琉氏ら、CSS 2024 学生論文賞、ハニーポット観測による新規エクスプロイト自動分類、仮識別子付与と協調的脆弱性開示（CVD）",
        "md_file": "2026-11-02_ep40_honeypot_novel_exploit_classification.md",
        "illust": "ep40_4koma.png",
        "figure": "fig40_honeypot_novel_exploit_classification.png"
    },
    {
        "num": 41,
        "id": "ep41",
        "title": "奪われた肖像と鏡の迷宮 〜画像逆引きで暴く偽ショッピングサイトの罠〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・長谷川深都穂氏・田辺瑠偉氏・藤田彬氏ら、CSS 2024 学生論文賞、正規ECサイトの商品画像を盗用・転載する偽ショッピングサイトの能動的画像逆引きクローリング手法",
        "md_file": "2026-11-02_ep41_rogue_ec_image_reverse_search.md",
        "illust": "ep41_4koma.png",
        "figure": "fig41_rogue_ec_image_reverse_search.png"
    },
    {
        "num": 42,
        "id": "ep42",
        "title": "極小の鍵と俊敏なる猫 〜超軽量認証付き暗号「Manx」とIoTの鼓動〜",
        "theme": "横浜国大SPIRAL四方順司教授（NexCrypt Lab長）・Alexandre Adomnicăi氏・峯松一彦氏ら、IEEE Internet of Things Journal 2024、超小型IoT機器・極短データ向け超軽量認証付き暗号方式「Manx」、最大2回のブロック暗号呼び出しとノンス再利用耐性",
        "md_file": "2026-11-02_ep42_manx_lightweight_authenticated_encryption.md",
        "illust": "ep42_4koma.png",
        "figure": "fig42_manx_lightweight_authenticated_encryption.png"
    },
    {
        "num": 43,
        "id": "ep43",
        "title": "偽りの標榜と影の巣窟 〜IoT不正機能データセット「DarkWrt」〜",
        "theme": "横浜国大SPIRAL上園大智氏・原悟史氏・佐々木貴之准教授・吉岡克成教授ら、MWS 2024 ベストプラクティカル研究賞、IoT機器ファームウェアに潜むバックドア・不正機能の体系的分類（トリガーと機能の2軸）と検証用オープンソースデータセット「DarkWrt」の構築",
        "md_file": "2026-11-03_ep43_darkwrt_iot_backdoors.md",
        "illust": "ep43_4koma.png",
        "figure": "fig43_darkwrt_iot_backdoors.png"
    },
    {
        "num": 44,
        "id": "ep44",
        "title": "語られぬ警鐘と眠る小箱 〜スマホ連携アプリが招くIoTの死角〜",
        "theme": "横浜国大SPIRAL本多凌大氏・櫛引淳之介氏・佐々木貴之准教授・吉岡克成教授ら、CSS 2024、IoT機器付属スマートフォン連携アプリを通じたセキュリティアドバイス提供状況の大規模調査、Android APKリバースエンジニアリング解析、更新推奨メッセージ欠如の現状とヒューマンファクター改善",
        "md_file": "2026-11-03_ep44_iot_companion_app_advisory_gap.md",
        "illust": "ep44_4koma.png",
        "figure": "fig44_iot_companion_app_advisory_gap.png"
    },
    {
        "num": 45,
        "id": "ep45",
        "title": "託されぬ秘密と白の掲示板 〜CCA安全な登録ベース暗号とFO変換の奇跡〜",
        "theme": "横浜国大SPIRAL四方順司教授（NexCrypt Lab長）・知久奏斗氏・原啓祐氏・橋本啓太郎氏・冨田斗威氏ら、CANS 2024 / CSS 2024 優秀論文賞、IDベース暗号（IBE）の鍵預託問題を克服する登録ベース暗号（RBE）への藤崎・岡本（FO）変換の厳密な構成法と最強の選択暗号文攻撃（IND-CCA）安全性証明",
        "md_file": "2026-11-03_ep45_rbe_fujisaki_okamoto_transformation.md",
        "illust": "ep45_4koma.png",
        "figure": "fig45_rbe_fujisaki_okamoto_transformation.png"
    },
    {
        "num": 46,
        "id": "ep46",
        "title": "鏡面のファサードと自動化の眼 〜WebUIを狙う広域スキャンとIoTプロファイリング〜",
        "theme": "横浜国大SPIRAL林嘉乃氏・合屋琴江氏・九鬼琉氏・藤井翔太氏・佐々木貴之准教授・吉岡克成教授ら、CSS 2025、WebUIを対象とした広域スキャンにおけるIoT機器プロファイリング自動化、ヘッドレスブラウザによる動的レンダリング解析、重要インフラと家庭用機器の非侵襲的特定",
        "md_file": "2026-11-04_ep46_webui_iot_profiling.md",
        "illust": "ep46_4koma.png",
        "figure": "fig46_webui_iot_profiling.png"
    },
    {
        "num": 47,
        "id": "ep47",
        "title": "禁制の扉と知性の解読 〜Basic認証応答とLLMによる大規模IoT識別〜",
        "theme": "三菱電機／横浜国大SPIRAL大塚瑠莉氏・インミンパパ特任准教授・吉岡克成教授ら、CSS 2025、HTTP 401 Basic認証応答（WWW-Authenticateヘッダのrealm文字列）に着目したIoT機器識別技術、大規模スキャンデータ（Censys）への適用とLLMによる未知バナーの文脈解読",
        "md_file": "2026-11-04_ep47_basic_auth_iot_identification.md",
        "illust": "ep47_4koma.png",
        "figure": "fig47_basic_auth_iot_identification.png"
    },
    {
        "num": 48,
        "id": "ep48",
        "title": "惑いの風潮と確証の盾 〜偽誤情報に抗う予防（プレバンキング）と訂正（デバンキング）の科学〜",
        "theme": "情報通信研究機構（NICT）／横浜国大SPIRAL松田美慧氏・鈴木悠氏・藤田彬氏・吉岡克成教授・笠間貴弘氏ら、CSS 2025 奨励賞、ソーシャルメディア上の偽誤情報拡散に対する予防（Pre-bunking）と事後訂正（Debunking）の大規模被験者実験（N=723）、具体的な反証提示による誤認訂正効果の実証と認知セキュリティ",
        "md_file": "2026-11-04_ep48_prebunking_debunking_misinformation.md",
        "illust": "ep48_4koma.png",
        "figure": "fig48_prebunking_debunking_misinformation.png"
    },
    {
        "num": 49,
        "id": "ep49",
        "title": "偽りの静寂と見破られた揺らぎ 〜LLM解析回避マルウェアとサンドボックスの攻防〜",
        "theme": "横浜国大SPIRAL松澤輝氏・久保颯汰氏・インミンパパ特任准教授・田辺瑠偉特任准教授・吉岡克成教授ら、CSS 2024 学生論文賞、LLM自動生成による解析回避（Anti-Sandbox）マルウェア検体の動的サンドボックスへの影響調査と透明検証環境の構築",
        "md_file": "2026-11-10_ep49_llm_evasion_malware_sandbox.md",
        "illust": "ep49_4koma.png",
        "figure": "fig49_llm_evasion_malware_sandbox.png"
    },
    {
        "num": 50,
        "id": "ep50",
        "title": "複製不能の微粒子と光の指紋 〜ナノ人工物メトリクスとフーリエスペクトルの奇跡〜",
        "theme": "横浜国大SPIRAL宮本岩麒氏・吉田直樹氏・吉岡克成教授・松本勉名誉教授ら、CSS 2024 学生論文賞、ナノスケールの微細構造（人工物メトリクス・PUF）を用いた物理的クローン検知、2次元フーリエ変換（空間周波数スペクトル）による高精度真贋判定",
        "md_file": "2026-11-10_ep50_nano_artifact_fourier_clone_detection.md",
        "illust": "ep50_4koma.png",
        "figure": "fig50_nano_artifact_fourier_clone_detection.png"
    },
    {
        "num": 51,
        "id": "ep51",
        "title": "託されし中継と軽やかな絆 〜プロキシ再認証と通信圧縮の数理〜",
        "theme": "横浜国大SPIRAL松岡耀志朗氏・知久奏斗氏・原啓祐氏・四方順司教授（NexCrypt Lab長）ら、NSS 2024、認証チャネル上での鍵サイズおよび通信量圧縮を実現する新暗号技術「プロキシ再認証（Proxy Re-Authentication: PRA）」の提案とゼロトラスト中継",
        "md_file": "2026-11-10_ep51_proxy_re_authentication.md",
        "illust": "ep51_4koma.png",
        "figure": "fig51_proxy_re_authentication.png"
    },
    {
        "num": 52,
        "id": "ep52",
        "title": "幾何学の迷路と深層の眼 〜格子暗号判定問題とディープラーニングの挑戦〜",
        "theme": "横浜国大SPIRAL山川恵太氏・四方順司教授（NexCrypt Lab長）、ISEC 2025、耐量子計算機暗号（PQC）の根幹を成す格子判定問題（LWE / Ring-LWE問題）に対する深層学習（機械学習攻撃）モデルの評価と安全パラメータ堅牢化",
        "md_file": "2026-11-10_ep52_lattice_decision_deep_learning.md",
        "illust": "ep52_4koma.png",
        "figure": "fig52_lattice_decision_deep_learning.png"
    },
    {
        "num": 53,
        "id": "ep53",
        "title": "地平を照らす統合の星座 〜脅威インテリジェンス基盤「INSITE」と未来への誓い〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・佐々木貴之准教授・インミンパパ特任准教授・九鬼琉氏・宮本岩麒氏ら、CSS 2024、攻撃観測網（ハニーポット）・OSINT・倫理的HUMINTを融合した次世代脅威インテリジェンス基盤「INSITE」",
        "md_file": "2026-11-10_ep53_insite_threat_fusion_platform.md",
        "illust": "ep53_4koma.png",
        "figure": "fig53_insite_threat_fusion_platform.png"
    },
    {
        "num": 54,
        "id": "ep54",
        "title": "奪われぬ署名と格子の誓い 〜キーエスクローなき耐量子IDベース署名〜",
        "theme": "横浜国大SPIRAL中村祐輝氏・原啓祐氏・佐藤慎悟准教授・四方順司教授（NexCrypt Lab長）、SCIS 2025、鍵発行局（KGC）による署名偽造の脅威（キーエスクロー問題）を排除した格子に基づく耐量子IDベース署名（IBS）の構成と厳密な否認防止性",
        "md_file": "2026-11-10_ep54_key_escrow_free_lattice_ibs.md",
        "illust": "ep54_4koma.png",
        "figure": "fig54_key_escrow_free_lattice_ibs.png"
    },
    {
        "num": 55,
        "id": "ep55",
        "title": "見えざる宛名と量子の夜 〜耐量子匿名IDベース暗号とFO変換〜",
        "theme": "横浜国大SPIRAL土屋有偉氏・冨田斗威氏・四方順司教授（NexCrypt Lab長）、SCIS 2025、耐量子計算機IDベース暗号（IBE）に対する藤崎・岡本（FO）変換の適用可能性と受取人のプライバシー（鍵プライバシー・匿名性 ANO-CCA）を両立する厳密な数理構成法",
        "md_file": "2026-11-10_ep55_pqc_anonymous_ibe_fo_transform.md",
        "illust": "ep55_4koma.png",
        "figure": "fig55_pqc_anonymous_ibe_fo_transform.png"
    },
    {
        "num": 56,
        "id": "ep56",
        "title": "幾何学の架け橋と双方向の絆 〜同種写像に基づくプロキシ再暗号化〜",
        "theme": "横浜国大SPIRAL陳家偉氏・趙亨騄氏・佐藤慎悟准教授・四方順司教授（NexCrypt Lab長）、MobiSec 2024、超特異楕円曲線の同種写像（Isogeny）に基づく双方向プロキシ再暗号化（Bidirectional PRE）の構成と耐量子クラウドデータ共有の安全性証明",
        "md_file": "2026-11-10_ep56_isogeny_proxy_re_encryption.md",
        "illust": "ep56_4koma.png",
        "figure": "fig56_isogeny_proxy_re_encryption.png"
    },
    {
        "num": 57,
        "id": "ep57",
        "title": "響き合う警鐘と未来の門出 〜マルチチャネルセキュリティと守護者たちの誓い（完結）〜",
        "theme": "横浜国大SPIRAL佐々木貴之准教授・秋山満昭客員教授（NTT社会情報研究所）・吉岡克成教授ら、SCIS 2025、IoT機器のセキュリティアドバイス提供に関する調査研究（マニュアル・Web管理画面・スマホアプリ・クラウド通知のマルチチャネル統合分析）、ヒューマンファクターとセキュリティUX",
        "md_file": "2026-11-10_ep57_multichannel_security_guidance_epilogue.md",
        "illust": "ep57_4koma.png",
        "figure": "fig57_multichannel_security_guidance_epilogue.png"
    },
    {
        "num": 58,
        "id": "ep58",
        "title": "影の潜入者と倫理の境界 〜Telegram地下空間の脅威分析とインフォームド・コンセント〜",
        "theme": "横浜国大SPIRAL久保裕貴氏・長山裕平氏・イン・ブォン氏・森達哉教授（早大/NICT）・吉岡克成教授、CSS 2025、メッセージングアプリ上のアンダーグラウンドコミュニティ調査における人的情報収集（HUMINT）手法の倫理的検討とインフォームド・コンセントの設計",
        "md_file": "2026-11-12_ep58_humint_telegram_informed_consent.md",
        "illust": "ep58_4koma.png",
        "figure": "fig58_telegram_humint_ethics.png"
    },
    {
        "num": 59,
        "id": "ep59",
        "title": "幾何に潜む罠と連鎖の暴風 〜古典McEliece暗号におけるマルチユーザー・バックドア解析〜",
        "theme": "横浜国大SPIRAL三浦優樹氏・趙亨騄氏・佐藤慎悟准教授・四方順司教授（NexCrypt Lab）、MobiSec 2024、符号ベース暗号Classic McElieceにおけるバックドア埋め込みの可能性およびマルチユーザー環境下でのバックドア検出・解読脆弱性の数学的解析",
        "md_file": "2026-11-12_ep59_mceliece_multiuser_backdoor.md",
        "illust": "ep59_4koma.png",
        "figure": "fig59_mceliece_multiuser_backdoor.png"
    },
    {
        "num": 60,
        "id": "ep60",
        "title": "凝縮する鍵と群テストの妙手 〜耐量子有界共謀IDベース暗号（BC-IBE）の極致〜",
        "theme": "横浜国大SPIRAL佐藤慎悟准教授・四方順司教授（NexCrypt Lab）、CANS 2024 / SCIS 2025、組合せ論的群テスト（Group Testing）と格子暗号（Lattice-based Cryptography）を融合したコンパクトな耐量子有界共謀IDベース暗号（BC-IBE）の構成",
        "md_file": "2026-11-12_ep60_compact_postquantum_bc_ibe.md",
        "illust": "ep60_4koma.png",
        "figure": "fig60_compact_bc_ibe_group_testing.png"
    },
    {
        "num": 61,
        "id": "ep61",
        "title": "電波の揺らぎと量子の跳躍 〜物理層セキュリティ（PLS）と秘密鍵共有アルゴリズム〜",
        "theme": "横浜国大SPIRAL松嶺大地氏・落合秀樹教授・四方順司教授、IEEE Access 2025、無線通信のフェージングチャネル特性を利用した物理層セキュリティ（PLS）における量子探索アルゴリズムの適用と秘密鍵共有容量（Secrecy Capacity）の極限解析",
        "md_file": "2026-11-12_ep61_quantum_physical_layer_security.md",
        "illust": "ep61_4koma.png",
        "figure": "fig61_quantum_physical_layer_security.png"
    },
    {
        "num": 62,
        "id": "ep62",
        "title": "脈打つ配線と沈黙の偽装 〜車載CANバス侵入検知とタイミング異常解析〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・佐々木貴之准教授ら、自動車サイバーセキュリティ、車載ネットワークCANにおける偽装メッセージ攻撃の検知、メッセージ周期性・送信時間間隔（IAT）解析、および物理電圧特性に基づくECUフィンガープリンティング",
        "md_file": "2026-11-15_ep62_can_bus_ids.md",
        "illust": "ep62_4koma.png",
        "figure": "fig62_can_bus_ids.png"
    },
    {
        "num": 63,
        "id": "ep63",
        "title": "濁流のマネーロンダリングと群の追跡 〜ダークウェブ暗号資産ミキサーのグラフクラスタリング〜",
        "theme": "横浜国大SPIRAL吉岡克成教授ら、サイバー犯罪エコシステム・暗号資産追跡、ダークウェブ上のマネーロンダリング技術（Tumbling / Mixer / Peel Chain）、UTXOグラフ解析とマルチインプット・ヒューリスティクスによるアドレスクラスタリング",
        "md_file": "2026-11-15_ep63_crypto_mixer_tracking.md",
        "illust": "ep63_4koma.png",
        "figure": "fig63_crypto_mixer_tracking.png"
    },
    {
        "num": 64,
        "id": "ep64",
        "title": "秘められた真実と格子の証明 〜耐量子非対話ゼロ知識証明（NIZK）の極致〜",
        "theme": "横浜国大SPIRAL四方順司教授・佐藤慎悟准教授（NexCrypt Lab）、耐量子暗号（PQC）、格子暗号、最短ベクトル問題（SVP/SIS/LWE）に基づく非対話ゼロ知識証明（NIZK）および検証可能計算（Verifiable Computation）",
        "md_file": "2026-11-15_ep64_lattice_nizk.md",
        "illust": "ep64_4koma.png",
        "figure": "fig64_lattice_nizk.png"
    },
    {
        "num": 65,
        "id": "ep65",
        "title": "光子の軌跡と崩壊の観測 〜量子鍵配送（QKD）と単一光子誤り訂正のフロンティア〜",
        "theme": "横浜国大SPIRAL落合秀樹教授・四方順司教授ら、量子情報科学・量子暗号、単一光子を用いた量子鍵配送（QKD）、BB84プロトコル・デコイ状態法、量子測定による状態収縮と盗聴検知、およびQBER解析と情報理論的安全性",
        "md_file": "2026-11-15_ep65_qkd_bb84.md",
        "illust": "ep65_4koma.png",
        "figure": "fig65_qkd_bb84.png"
    },
    {
        "num": 66,
        "id": "ep66",
        "title": "揺らぎのヴェールと共有の盾 〜サイバー脅威インテリジェンスの差分プライバシー〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・佐々木貴之准教授ら、サイバーセキュリティ情報共有（CTI）、組織間での攻撃統計の安全な共有、差分プライバシー（Differential Privacy）、ラプラス機構および局所差分プライバシー（LDP）の適用",
        "md_file": "2026-11-16_ep66_differential_privacy_cti.md",
        "illust": "ep66_4koma.png",
        "figure": "fig66_differential_privacy_cti.png"
    },
    {
        "num": 67,
        "id": "ep67",
        "title": "漏れ出る電流と隠蔽の仮面 〜耐量子格子暗号ハードウェアと相関電力解析（CPA）〜",
        "theme": "横浜国大SPIRAL四方順司教授・松本勉名誉教授ら、ハードウェアセキュリティ、サイドチャネル攻撃、耐量子暗号（ML-KEM / Kyber）のFPGA/ASIC実装に対する相関電力解析（CPA）、数論変換（NTT）乗算の漏洩とマスキング対策",
        "md_file": "2026-11-16_ep67_lattice_cpa_masking.md",
        "illust": "ep67_4koma.png",
        "figure": "fig67_lattice_cpa_masking.png"
    },
    {
        "num": 68,
        "id": "ep68",
        "title": "分割された鍵と合意の輪 〜秘密分散と閾値署名（MPC）のWeb3資産防衛〜",
        "theme": "横浜国大SPIRAL四方順司教授・佐藤慎悟准教授（NexCrypt Lab）、暗号数理・情報セキュリティ、セキュアマルチパーティ計算（MPC）、シャミアの秘密分散法、および閾値ECDSA/EdDSA署名による分散資産カストディ",
        "md_file": "2026-11-16_ep68_mpc_threshold_signatures.md",
        "illust": "ep68_4koma.png",
        "figure": "fig68_mpc_threshold_signatures.png"
    },
    {
        "num": 69,
        "id": "ep69",
        "title": "暴走するポインタと所有権の規律 〜レガシーC言語デーモンのメモリ安全化（Rust）革命〜",
        "theme": "横浜国大SPIRAL吉岡克成教授ら、システムソフトウェアセキュリティ、メモリ安全性、バッファオーバーフロー・Use-After-Free脆弱性の根絶、C/C++製インフラネットワークデーモンのRust言語による再設計と形式検証",
        "md_file": "2026-11-16_ep69_memory_safety_rust.md",
        "illust": "ep69_4koma.png",
        "figure": "fig69_memory_safety_rust.png"
    },
    {
        "num": 70,
        "id": "ep70",
        "title": "宙を駆ける光条と軌道の防壁 〜低軌道衛星コンステレーション光ISL通信防御〜",
        "theme": "横浜国大SPIRAL落合秀樹教授・四方順司教授ら、宇宙サイバーセキュリティ、低軌道（LEO）衛星コンステレーションにおける光衛星間通信（OISL）、ドップラーシフト補償、および軌道上での量子暗号鍵配送と指向性ビーム追尾防衛",
        "md_file": "2026-11-18_ep70_satellite_oisl_security.md",
        "illust": "ep70_4koma.png",
        "figure": "fig70_satellite_oisl_security.png"
    },
    {
        "num": 71,
        "id": "ep71",
        "title": "封じられた演算と数理の奇跡 〜完全準同型暗号（FHE）とプライバシー保護クラウドAI〜",
        "theme": "横浜国大SPIRAL四方順司教授・佐藤慎悟准教授（NexCrypt Lab）、格子暗号・完全準同型暗号（FHE）、CKKS / TFHEスキーム、クラウド上での暗号化生体データ・ゲノム情報の非復号AI推論、ブートストラッピングによるノイズ成長制御",
        "md_file": "2026-11-18_ep71_fhe_cloud_ai.md",
        "illust": "ep71_4koma.png",
        "figure": "fig71_fhe_cloud_ai.png"
    },
    {
        "num": 72,
        "id": "ep72",
        "title": "囁く悪意と二重の防壁 〜自律型AIエージェントのプロンプトインジェクション防御〜",
        "theme": "横浜国大SPIRAL吉岡克成教授ら、AI・機械学習セキュリティ、自律型LLMエージェントに対する間接的プロンプトインジェクション攻撃の脅威、特権分離（Privileged vs. Quarantined）に基づくDual-LLMガードレールアーキテクチャ、およびツール実行の形式的アクセス制御",
        "md_file": "2026-11-18_ep72_dual_llm_guardrail.md",
        "illust": "ep72_4koma.png",
        "figure": "fig72_dual_llm_guardrail.png"
    },
    {
        "num": 73,
        "id": "ep73",
        "title": "命を刻む脈動と隔離の回廊 〜医療IoMT機器と院内ゼロトラスト・マイクロセグメンテーション〜",
        "theme": "横浜国大SPIRAL吉岡克成教授・佐々木貴之准教授ら、医療サイバーセキュリティ、病院内ネットワークにおける輸液ポンプ・生体情報モニタの脆弱性、マイクロセグメンテーションとパッシブトラフィックプロファイリングによるゼロトラスト院内防衛",
        "md_file": "2026-11-18_ep73_medical_iomt_zerotrust.md",
        "illust": "ep73_4koma.png",
        "figure": "fig73_medical_iomt_zerotrust.png"
    },
    {
        "num": 74,
        "id": "ep74",
        "title": "深海の脈動と光の反響 〜海底光ファイバーケーブルと分布型音響センシング（DAS）〜",
        "theme": "横浜国大SPIRAL落合秀樹教授・四方順司教授ら、重要インフラセキュリティ、国際通信の99%を担う海底光ファイバーケーブルの物理防衛、分布型光ファイバー音響センシング（DAS）、OTDR、および量子暗号中継による深海物理盗聴検知",
        "md_file": "2026-11-18_ep74_subsea_cable_security.md",
        "illust": "ep74_4koma.png",
        "figure": "fig74_subsea_cable_security.png"
    },
    {
        "num": 75,
        "id": "ep75",
        "title": "螺旋の記録と生命の暗号 〜DNAストレージ暗号化と合成生物学セキュリティ〜",
        "theme": "横浜国大SPIRAL四方順司教授・吉岡克成教授ら、分子サイバーセキュリティ・バイオインフォマティクス、DNAデータストレージ、4進数塩基配列への暗号文マッピング、ファウンテン符号による誤り訂正、および人工遺伝子合成における生物学的改ざん検知",
        "md_file": "2026-11-18_ep75_dna_storage_encryption.md",
        "illust": "ep75_4koma.png",
        "figure": "fig75_dna_storage_encryption.png"
    },
    {
        "num": 76,
        "id": "ep76",
        "title": "盗まれる知性と数理の透かし 〜AIモデル抽出攻撃と知的財産ウォーターマーキング〜",
        "theme": "横浜国大SPIRAL四方順司教授・吉岡克成教授ら、AI・機械学習セキュリティ（Adversarial AI）、APIクエリを介した機械学習モデル盗難・モデル抽出（Model Extraction / Model Stealing）攻撃の脅威、知的財産保護のための暗号学的電子透かし（Model Watermarking）、およびバックドア埋め込み型所有権証明アルゴリズム",
        "md_file": "2026-11-18_ep76_model_extraction_watermarking.md",
        "illust": "ep76_4koma.png",
        "figure": "fig76_model_extraction_watermarking.png"
    },
    {
        "num": 77,
        "id": "ep77",
        "title": "虚空の反射と調和の鍵 〜再構成可能インテリジェントサーフェス（RIS）と物理層秘密鍵共有〜",
        "theme": "横浜国大SPIRAL落合秀樹教授・四方順司教授ら、次世代ワイヤレス通信（6G / Beyond 5G）、物理層セキュリティ（PLS）、再構成可能インテリジェントサーフェス（RIS / メタサーフェス反射板）、電波伝搬路の能動制御による秘密容量最大化、およびチャネル状態情報（CSI）の人工的ランダム化による秘密鍵共有",
        "md_file": "2026-11-18_ep77_ris_physical_layer_security.md",
        "illust": "ep77_4koma.png",
        "figure": "fig77_ris_physical_layer_security.png"
    },
    {
        "num": 78,
        "id": "ep78",
        "title": "偽りの蜜壺と目覚める罠 〜暗号学的ハニートークンと能動的欺瞞（ディセプション）防御〜",
        "theme": "横浜国大SPIRAL吉岡克成教授ら、サイバー欺瞞技術（Cyber Deception Technology）、ハニーポット・ハニートークン（Honeytokens）、クラウド環境（AWS/GCP/GitHub）における暗号学的偽装認証情報の配置、攻撃者の侵入偵察行動のゼロ遅延検知、および能動的インシデントレスポンス",
        "md_file": "2026-11-18_ep78_honeytoken_deception.md",
        "illust": "ep78_4koma.png",
        "figure": "fig78_honeytoken_deception.png"
    },
    {
        "num": 79,
        "id": "ep79",
        "title": "シリコンの鼓動と偽らざる指紋 〜ハードウェア・トロイの木馬検出とPUF物理複製困難関数〜",
        "theme": "半導体サプライチェーンセキュリティ、非信頼ファウンドリ、ハードウェア型トロイの木馬（Hardware Trojan）、製造ばらつきを利用した物理複製困難関数（PUF: Physical Unclonable Function）、SRAM PUF、ヘルパーデータとFuzzy Extractorによる暗号鍵生成、サイドチャネル過渡電流解析",
        "md_file": "2026-11-20_ep79_hardware_trojan_puf.md",
        "illust": "ep79_4koma.png",
        "figure": "fig79_hardware_trojan_puf.png"
    },
    {
        "num": 80,
        "id": "ep80",
        "title": "量子を超克する盲目計算 〜ブラインド量子計算（BQC）と遠隔検証プロトコル〜",
        "theme": "量子クラウドセキュリティ、ブラインド量子計算（BQC: Blind Quantum Computation）、測定型量子計算（MBQC: Measurement-Based Quantum Computing）、クラスタ状態、トラップ量子ビット、検証可能BQC（Verifiable BQC）、クライアントデータの情報理論的安全秘匿",
        "md_file": "2026-11-20_ep80_blind_quantum_computation.md",
        "illust": "ep80_4koma.png",
        "figure": "fig80_blind_quantum_computation.png"
    },
    {
        "num": 81,
        "id": "ep81",
        "title": "深層モデルの遺却証明 〜機械学習アンラーニング（Machine Unlearning）と忘却の数学的保証〜",
        "theme": "プライバシー保護AI、忘れられる権利（Right to be Forgotten / GDPR Article 17）、機械学習アンラーニング（Machine Unlearning）、メンバーシップ推論攻撃（MIA）、Influence Function（影響関数）、SISAアーキテクチャ、サーティファイド・アンラーニング、差分プライバシー忘却保証",
        "md_file": "2026-11-20_ep81_machine_unlearning.md",
        "illust": "ep81_4koma.png",
        "figure": "fig81_machine_unlearning.png"
    },
    {
        "num": 82,
        "id": "ep82",
        "title": "閉ざされた要塞と遠隔の信憑 〜コンフィデンシャル・コンピューティングとリモートアテステーション〜",
        "theme": "コンフィデンシャル・コンピューティング（Confidential Computing）、ハードウェア信頼実行環境（TEE: Trusted Execution Environment）、Intel SGX / AMD SEV-SNP / Intel TDX、エンクレーブ暗号化メモリ、非信頼クラウドハイパーバイザー・ホストOSからの完全防御、リモートアテステーション（遠隔署名検証）、ECDSA/EPID引用署名",
        "md_file": "2026-11-22_ep82_confidential_computing_tee.md",
        "illust": "ep82_4koma.png",
        "figure": "fig82_confidential_computing_tee.png"
    },
    {
        "num": 83,
        "id": "ep83",
        "title": "潜航する影とカーネルの守護瞳 〜eBPFによるゼロオーバーヘッド監視とルートキット検知〜",
        "theme": "Linuxカーネルセキュリティ、ステルス・ルートキット（Rootkit）、システムコール改ざん（sys_call_tableフック）、Direct Kernel Object Manipulation (DKOM)、eBPF（extended Berkeley Packet Filter）、静的JITベリファイア、kprobe / tracepointによるインカーネル監視、ゼロオーバーヘッドの脅威遮断",
        "md_file": "2026-11-22_ep83_ebpf_kernel_security.md",
        "illust": "ep83_4koma.png",
        "figure": "fig83_ebpf_kernel_security.png"
    },
    {
        "num": 84,
        "id": "ep84",
        "title": "格子の盾と新時代の握手 〜耐量子TLS 1.3とML-KEMハイブリッド鍵交換〜",
        "theme": "耐量子計算機暗号（PQC: Post-Quantum Cryptography）、NIST FIPS 203標準（ML-KEM / CRYSTALS-Kyber）、TLS 1.3ハンドシェイク、古典楕円曲線（X25519）と格子暗号のハイブリッド鍵交換（X25519MLKEM768）、Store-Now-Decrypt-Later（SNDL）盗聴脅威の根絶",
        "md_file": "2026-11-22_ep84_post_quantum_tls13.md",
        "illust": "ep84_4koma.png",
        "figure": "fig84_post_quantum_tls13.png"
    },
    {
        "num": 85,
        "id": "ep85",
        "title": "操られる知性と自律の檻 〜AIエージェントのツール悪用攻撃と権限サンドボックス〜",
        "theme": "自律型AIエージェントセキュリティ、Tool Calling / Function Calling、Model Context Protocol（MCP）、間接プロンプトインジェクション（Indirect Prompt Injection）、不正シェル実行・API乱用、ケーパビリティベースド・サンドボックス、デュアルLLMによる意図検証とHuman-in-the-Loop承認",
        "md_file": "2026-11-25_ep85_ai_agent_security_sandbox.md",
        "illust": "ep85_4koma.png",
        "figure": "fig85_ai_agent_security_sandbox.png"
    },
    {
        "num": 86,
        "id": "ep86",
        "title": "インフラを蝕む見えざる系譜 〜産業制御システム（OT/ICS）ファームウェアと暗号学的SBOM〜",
        "theme": "重要インフラセキュリティ、産業制御システム（ICS/SCADA）、プログラマブルロジックコントローラ（PLC）ファームウェア、サプライチェーン攻撃、ソフトウェア部品表（SBOM: Software Bill of Materials）、CycloneDX / SPDX、in-totoサプライチェーン暗号学的証明、マークル木（Merkle Tree）ハッシュ検証",
        "md_file": "2026-11-25_ep86_ics_firmware_sbom.md",
        "illust": "ep86_4koma.png",
        "figure": "fig86_ics_firmware_sbom.png"
    },
    {
        "num": 87,
        "id": "ep87",
        "title": "秘匿の数理と推論の確証 〜ゼロ知識機械学習（ZK-ML）と検証可能AI〜",
        "theme": "ゼロ知識機械学習（ZK-ML: Zero-Knowledge Machine Learning）、検証可能計算（Verifiable Computation）、zk-SNARKs / PlonKish / Halo2、算術回路（Arithmetic Circuit）変換、有限体量子化、AIモデル重みと患者生体データの完全秘匿、推論結果の数学的完全性証明",
        "md_file": "2026-11-25_ep87_zk_machine_learning.md",
        "illust": "ep87_4koma.png",
        "figure": "fig87_zk_machine_learning.png"
    }
]

# Auto-discover any newly generated episodes in content/ beyond the static catalog above
_known_nums = {ep["num"] for ep in episodes}
for _md_path in sorted(glob.glob(os.path.join(CONTENT_DIR, "*_ep*.md"))):
    _md_name = os.path.basename(_md_path)
    _m_ep = re.search(r"_ep(\d+)_", _md_name)
    if not _m_ep:
        continue
    _ep_num = int(_m_ep.group(1))
    if _ep_num in _known_nums:
        continue
    with open(_md_path, "r", encoding="utf-8") as _fp:
        _raw = _fp.read()
    _parts = _raw.split("---")
    _fm = _parts[1] if len(_parts) >= 3 else ""
    _t_m = re.search(r'^title:\s*"?([^"\n]+)"?', _fm, re.MULTILINE)
    _raw_title = _t_m.group(1).strip() if _t_m else f"第{_ep_num}話"
    _clean_title = re.sub(r"^第\s*\d+\s*話\s*", "", _raw_title).strip()
    _th_m = re.search(r'^theme:\s*"?([^"\n]+)"?', _fm, re.MULTILINE)
    _theme = _th_m.group(1).strip() if _th_m else "先端サイバーセキュリティ技術"
    _cov_m = re.search(r'^cover_image:\s*"?([^"\n]+)"?', _fm, re.MULTILINE)
    _fig_m = re.search(r'^figure_image:\s*"?([^"\n]+)"?', _fm, re.MULTILINE)
    episodes.append({
        "num": _ep_num,
        "id": f"ep{_ep_num:02d}",
        "title": _clean_title,
        "theme": _theme,
        "md_file": _md_name,
        "illust": _cov_m.group(1).strip() if _cov_m else f"ep{_ep_num:02d}_4koma.png",
        "figure": _fig_m.group(1).strip() if _fig_m else f"fig{_ep_num:02d}_diagram.png",
    })
    _known_nums.add(_ep_num)

episodes.sort(key=lambda x: x["num"])

def parse_markdown_to_html(md_path):
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Split frontmatter
    parts = content.split("---")
    if len(parts) >= 3:
        body = "---".join(parts[2:]).strip()
    else:
        body = content.strip()

    # Extract 4-Koma Script if present
    script_match = re.search(r"## 💬 4コマ漫画キャラクターセリフ（日・英対訳）\s*\n(.*?)(?=\n## |\Z)", body, re.DOTALL)
    script_raw = script_match.group(1).strip() if script_match else ""
    script_html = ""
    if script_raw:
        # Parse table rows
        rows = [r.strip() for r in script_raw.split("\n") if r.strip().startswith("|") and not "---" in r and not "シチュエーション" in r]
        items_html = []
        for r in rows:
            cols = [c.strip() for c in r.split("|")[1:-1]]
            if len(cols) >= 4:
                koma_num_raw, situ_raw, ja_raw, en_raw = cols[0], cols[1], cols[2], cols[3]
                # clean formatting
                koma_label = re.sub(r"<br>", " ", koma_num_raw).replace("**", "").strip()
                situ_text = re.sub(r"<br>", "<br>", situ_raw).replace("**", "<strong>").replace("</strong>", "</strong>") # preserve simple tags
                
                # Format character dialogues
                ja_formatted = ja_raw.replace("<br>", "<br>")
                ja_formatted = re.sub(r"\*\*(.*?)\*\*:", r'<span class="koma-char-name">[\1]</span>', ja_formatted)
                
                en_formatted = en_raw.replace("<br>", "<br>")
                en_formatted = re.sub(r"\*\*(.*?)\*\*:", r'<span class="koma-char-name">[\1]</span>', en_formatted)

                item = f"""
                <div class="koma-panel-item">
                  <div class="koma-panel-badge">{html.escape(koma_label)}</div>
                  <div class="koma-panel-body">
                    <div class="koma-situation">{situ_text}</div>
                    <div class="koma-dialogue-ja">🗣️ {ja_formatted}</div>
                    <div class="koma-dialogue-en">🌐 {en_formatted}</div>
                  </div>
                </div>
                """
                items_html.append(item)
        
        if items_html:
            script_html = f"""
            <div class="koma-script-box">
              <div class="koma-script-header">
                <h3>💬 4コマ漫画キャラクターセリフ (Story Dialogue Script)</h3>
                <span class="lang-tag">日・英バイリンガル (JA / EN)</span>
              </div>
              <div class="koma-panels-list">
                {''.join(items_html)}
              </div>
            </div>
            """

    # Extract novel
    novel_match = re.search(r"## 📖 小説本文\s*\n(.*?)(?=\n## |\Z)", body, re.DOTALL)
    if novel_match:
        novel_raw = novel_match.group(1).strip()
    else:
        # Fallback for episodes structured directly with ### headings
        fallback_body = re.sub(r"## 💬 4コマ漫画キャラクターセリフ.*?(?=\n## |\Z)", "", body, flags=re.DOTALL)
        fallback_body = re.sub(r"## 💡 高校生のためのセキュリティ深掘りコラム.*?(?=\n## |\Z)", "", fallback_body, flags=re.DOTALL)
        novel_raw = fallback_body.strip()

    # Extract column
    column_match = re.search(r"## 💡 高校生のためのセキュリティ深掘りコラム\s*\n(.*?)(?=\n## |\Z)", body, re.DOTALL)
    column_raw = column_match.group(1).strip() if column_match else ""

    # Convert novel paragraphs
    novel_paragraphs = []
    for para in novel_raw.split("\n\n"):
        para = para.strip()
        if not para:
            continue
        if para == "***" or para == "* * *":
            novel_paragraphs.append('<div class="scene-break">✦ ✦ ✦</div>')
        elif para.startswith("「") or para.startswith("『"):
            novel_paragraphs.append(f'<p class="dialogue">{html.escape(para)}</p>')
        else:
            novel_paragraphs.append(f'<p>{html.escape(para)}</p>')
    novel_html = "\n".join(novel_paragraphs)

    # Convert column subsections
    column_html_parts = []
    col_sections = re.split(r"### (.*?)\n", column_raw)
    if len(col_sections) > 1:
        for i in range(1, len(col_sections), 2):
            sec_title = col_sections[i].strip()
            sec_body = col_sections[i+1].strip() if i+1 < len(col_sections) else ""
            
            lines = []
            for line in sec_body.split("\n"):
                line = line.strip()
                if not line:
                    continue
                line = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", line)
                line = re.sub(r"`(.*?)`", r"<code>\1</code>", line)
                if line.startswith("- "):
                    lines.append(f"<li>{line[2:]}</li>")
                elif re.match(r"^\d+\.\s", line):
                    lines.append(f"<li>{line[3:]}</li>")
                else:
                    lines.append(f"<p>{line}</p>")
            
            body_html = "\n".join(lines)
            if "<li>" in body_html:
                body_html = f"<ul>{body_html}</ul>"

            column_html_parts.append(f"""
            <div class="column-box">
              <h3>💡 {html.escape(sec_title)}</h3>
              <div class="column-content">
                {body_html}
              </div>
            </div>
            """)
    column_html = "\n".join(column_html_parts)

    return script_html, novel_html, column_html

# Build each episode page
for idx, ep in enumerate(episodes):
    prev_ep = episodes[idx-1] if idx > 0 else None
    next_ep = episodes[idx+1] if idx < len(episodes)-1 else None

    script_html, novel_html, column_html = parse_markdown_to_html(os.path.join(CONTENT_DIR, ep["md_file"]))

    prev_link = f'<a href="{prev_ep["id"]}.html" class="nav-btn">← 第{prev_ep["num"]:02d}話: {html.escape(prev_ep["title"][:18])}...</a>' if prev_ep else '<span class="nav-disabled">最初のエピソード</span>'
    next_link = f'<a href="{next_ep["id"]}.html" class="nav-btn next">第{next_ep["num"]:02d}話: {html.escape(next_ep["title"][:18])}... →</a>' if next_ep else '<span class="nav-disabled">最新エピソード</span>'

    story_html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>第{ep['num']:02d}話 {html.escape(ep['title'])} | 放課後サイバーディフェンス・ラボ</title>
  <link rel="stylesheet" href="../assets/css/style.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Shippori+Mincho:wght@400;600;700&display=swap" rel="stylesheet">
</head>
<body>

  <header class="story-header">
    <div class="container">
      <div class="breadcrumb">
        <a href="../index.html">トップ (目次)</a> &gt; <span>第{ep['num']:02d}話</span>
      </div>
      <div class="story-ep-tag">Episode {ep['num']:02d}</div>
      <h1 class="story-main-title">{html.escape(ep['title'])}</h1>
      <div class="story-meta">
        <span>📚 学習テーマ: <strong>{html.escape(ep['theme'])}</strong></span>
        <span>🏫 登場人物: 城崎悠真（部長・高2）、橘葵（部員・高2）、芹沢涼香准教授（大学メンター）</span>
      </div>
    </div>
  </header>

  <main class="container story-container">

    <!-- ストーリーイラスト (4コマ漫画) -->
    <section class="visual-card">
      <div class="visual-header">
        <h2>🎨 4コマ漫画挿絵（文字なし）</h2>
        <span class="visual-badge">AI高解像度生成</span>
      </div>
      <div class="visual-body">
        <img src="../assets/images/{ep['illust']}" alt="第{ep['num']:02d}話 ストーリーイラスト" class="responsive-img">
        <p class="caption">▲ 【挿絵】青葉台高校 情報科学部＆帝都科学大学サイバーディフェンス・ラボでの実践シーン</p>
      </div>
    </section>

    <!-- 4コマ漫画セリフ（日・英バイリンガル）※存在する場合 -->
    {script_html}

    <!-- 小説本文 -->
    <section class="novel-section">
      <div class="section-title">
        <h2>📖 小説本文</h2>
      </div>
      <div class="novel-body">
        {novel_html}
      </div>
    </section>

    <!-- TikZ 技術構造図解 -->
    <section class="visual-card">
      <div class="visual-header">
        <h2>📊 セキュリティ構造図解 (TikZ LuaLaTeX生成)</h2>
        <span class="visual-badge">国家安全基準・工学図解</span>
      </div>
      <div class="visual-body">
        <img src="../assets/images/{ep['figure']}" alt="第{ep['num']:02d}話 セキュリティ構造図解" class="responsive-img">
        <p class="caption">▲ 【技術構造図】IPAデジタルスキル標準・国際規格に準拠した仕組みのモデル化</p>
      </div>
    </section>

    <!-- 深掘りコラム -->
    <section class="column-section">
      <div class="section-title">
        <h2>💡 高校生のためのセキュリティ深掘りコラム ＆ 大学進路ガイド</h2>
      </div>
      {column_html}
    </section>

    <!-- 前後ナビゲーション -->
    <nav class="episode-nav">
      {prev_link}
      <a href="../index.html" class="nav-btn center">目次に戻る</a>
      {next_link}
    </nav>

  </main>

  <footer class="site-footer">
    <p>© 2026 放課後サイバーディフェンス・ラボ (Cybersecurity Novel Library)</p>
    <p>Repository: <a href="https://github.com/k518-2026/cybersecurity-novel" target="_blank" rel="noopener" style="color: var(--primary);">k518-2026/cybersecurity-novel</a></p>
  </footer>

</body>
</html>
"""

    out_html = os.path.join(STORIES_DIR, f"{ep['id']}.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(story_html)
    print("Created story page:", out_html)

# Build Top Index Page (docs/index.html)
cards_html = []
for ep in episodes:
    # Determine arc classification
    if ep['num'] <= 15:
        arc = "part1"
        arc_label = "第1部: 高校編"
    elif ep['num'] <= 20:
        arc = "part2_adv"
        arc_label = "第2部: 先端編"
    else:
        arc = "part2_spiral"
        arc_label = "第2部: SPIRAL編"

    searchable_text = f"Episode {ep['num']:02d} 第{ep['num']}話 {ep['title']} {ep['theme']} {arc_label}".lower()

    card = f"""
    <div class="card" data-num="{ep['num']}" data-arc="{arc}" data-search="{html.escape(searchable_text)}">
      <img src="assets/images/{ep['illust']}" alt="第{ep['num']:02d}話 挿絵" class="card-thumb" loading="lazy">
      <div class="card-body">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
          <div class="card-ep">Episode {ep['num']:02d}</div>
          <span style="font-size: 0.75rem; font-weight: 700; color: #64748b; background: #f1f5f9; padding: 0.15rem 0.5rem; border-radius: 9999px;">{arc_label}</span>
        </div>
        <h2 class="card-title">{html.escape(ep['title'])}</h2>
        <p class="card-theme"><strong>学習テーマ:</strong> {html.escape(ep['theme'])}</p>
        <a href="stories/{ep['id']}.html" class="card-btn">小説と図解を読む →</a>
      </div>
    </div>
    """
    cards_html.append(card)

index_html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>放課後サイバーディフェンス・ラボ 〜高校生からはじめるサイバーセキュリティと大学情報科学の扉〜</title>
  <link rel="stylesheet" href="assets/css/style.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Shippori+Mincho:wght@400;600;700&display=swap" rel="stylesheet">
</head>
<body>

  <header class="site-header">
    <div class="site-title">放課後サイバーディフェンス・ラボ</div>
    <div class="site-subtitle">〜高校生からはじめるサイバーセキュリティと大学情報科学の扉〜</div>
    <div class="nav-badges">
      <span class="badge">IPA デジタルスキル標準 (DSS) 準拠</span>
      <span class="badge">国家サイバー統括室 (cyber.go.jp) 啓発方針</span>
      <span class="badge">デジタル庁・総務省ガイドライン</span>
      <span class="badge">米CISA / 国際セキュリティ基準</span>
      <span class="badge">横浜国大 SPIRAL 論文探訪</span>
      <span class="badge">大学情報科学・工学進学ガイド</span>
    </div>
  </header>

  <main class="container">
    <section style="background: white; border-radius: 1rem; padding: 2rem; margin-bottom: 2.5rem; border: 1px solid var(--border-color); box-shadow: 0 4px 15px rgba(0,0,0,0.03);">
      <h2 style="font-size: 1.4rem; color: var(--secondary); margin-bottom: 0.8rem;">📖 このライブラリについて</h2>
      <p style="color: #475569; font-size: 0.98rem; line-height: 1.8;">
        高校生がサイバーセキュリティの面白さや重要性に触れ、将来の情報科学系・工学系大学への進学やセキュリティ専門職を目指すための入門ライトノベルです。<br>
        <strong>第1部（第1話〜第15話）</strong>：橘 葵＆城崎 悠真が、パスワード認証から暗号、クラウド、AI防御までの基礎原理を習得して大学進学へ。<br>
        <strong>第2部 先端編（第16話〜第20話）</strong>：新入生の神崎 蓮＆白石 結衣が、IoT、ゼロトラスト、ハードウェア解析、社会重要インフラ防御に挑む！<br>
        <strong>第2部 横浜国大SPIRAL探訪編（第21話〜第75話）</strong>：暗号数理・FHE・DNAストレージ（四方教授・佐藤准教授）、IoT・マルウェア解析・車載・AIエージェント・医療IoMT（吉岡教授・イン特任准教授・佐々木准教授）、通信・物理層・海底光ケーブル・宇宙光通信（落合教授）、ハードウェア・人工物メトリクス（松本名誉教授）、認知セキュリティ（NICT連携）、セキュリティUX（NTT連携）など最新研究論文の知見を高校生向けにストーリー化！
      </p>
    </section>

    <!-- 検索・ソート・絞り込みコントロールパネル -->
    <section class="controls-panel" aria-label="エピソード検索・絞り込み操作">
      <div class="controls-top-row">
        <!-- リアルタイム検索バー -->
        <div class="search-box-wrapper">
          <span class="search-icon">🔍</span>
          <input type="search" id="searchInput" class="search-input" placeholder="キーワード検索 (例: 暗号, IoT, ルーター, 偽装, マルウェア, 第75話, INSITE)..." autocomplete="off">
        </div>

        <!-- 表示順序ソートセレクター -->
        <div class="sort-box-wrapper">
          <label for="sortOrderSelect" class="sort-label">表示順序:</label>
          <select id="sortOrderSelect" class="sort-select">
            <option value="ep-asc">第1話から順（昇順）</option>
            <option value="ep-desc">最新話から順（降順）</option>
          </select>
        </div>
      </div>

      <!-- シリーズ・編別フィルタータブ -->
      <div class="filter-tabs-row">
        <span class="filter-tab-label">シリーズ絞り込み:</span>
        <button type="button" class="filter-btn active" data-filter="all">すべて (全75話)</button>
        <button type="button" class="filter-btn" data-filter="part2_spiral">SPIRAL論文探訪編 (第21〜75話)</button>
        <button type="button" class="filter-btn" data-filter="part2_adv">先端セキュリティ編 (第16〜20話)</button>
        <button type="button" class="filter-btn" data-filter="part1">高校情報科学部編 (第1〜15話)</button>
      </div>

      <!-- 件数表示 & リセットボタン -->
      <div class="controls-status-row">
        <div>
          該当件数: <span id="resultsCount" class="results-count-badge">75</span> 件 / 全75話中
        </div>
        <div>
          <button type="button" id="resetFiltersBtn" class="reset-filters-btn">検索・条件をリセット</button>
        </div>
      </div>
    </section>

    <div id="noResultsBox" class="no-results-box">
      <div class="no-results-icon">🔎</div>
      <div class="no-results-text">該当するエピソードが見つかりませんでした</div>
      <div class="no-results-sub">検索キーワードを変更するか、フィルター条件をリセットしてお試しください。</div>
      <button type="button" id="noResultsResetBtn" class="filter-btn active" style="display: inline-block;">条件をすべてリセット</button>
    </div>

    <div class="episodes-grid" id="episodesGrid">
      {''.join(cards_html)}
    </div>
  </main>

  <footer class="site-footer">
    <p>© 2026 放課後サイバーディフェンス・ラボ (Cybersecurity Novel Library)</p>
    <p>Repository: <a href="https://github.com/k518-2026/cybersecurity-novel" target="_blank" rel="noopener" style="color: var(--primary);">k518-2026/cybersecurity-novel</a></p>
  </footer>

  <script>
    document.addEventListener('DOMContentLoaded', () => {{
      const searchInput = document.getElementById('searchInput');
      const sortSelect = document.getElementById('sortOrderSelect');
      const filterBtns = document.querySelectorAll('.filter-btn[data-filter]');
      const resetBtn = document.getElementById('resetFiltersBtn');
      const noResultsResetBtn = document.getElementById('noResultsResetBtn');
      const resultsCountEl = document.getElementById('resultsCount');
      const noResultsBox = document.getElementById('noResultsBox');
      const grid = document.getElementById('episodesGrid');
      const cards = Array.from(grid.querySelectorAll('.card'));

      let currentFilter = 'all';
      let currentQuery = '';
      let currentSort = 'ep-asc';

      function updateGrid() {{
        const query = currentQuery.trim().toLowerCase();
        let visibleCount = 0;

        cards.forEach(card => {{
          const num = parseInt(card.dataset.num, 10);
          const arc = card.dataset.arc;
          const searchContent = card.dataset.search || '';

          // Check arc filter
          const matchesFilter = (currentFilter === 'all') || (arc === currentFilter);

          // Check search query
          const matchesQuery = !query || searchContent.includes(query);

          if (matchesFilter && matchesQuery) {{
            card.style.display = '';
            visibleCount++;
          }} else {{
            card.style.display = 'none';
          }}
        }});

        // Sort cards
        cards.sort((a, b) => {{
          const numA = parseInt(a.dataset.num, 10);
          const numB = parseInt(b.dataset.num, 10);
          return currentSort === 'ep-desc' ? (numB - numA) : (numA - numB);
        }});

        // Re-append to preserve sorted order in DOM
        cards.forEach(card => grid.appendChild(card));

        // Update counter & empty state
        resultsCountEl.textContent = visibleCount;
        if (visibleCount === 0) {{
          noResultsBox.style.display = 'block';
        }} else {{
          noResultsBox.style.display = 'none';
        }}
      }}

      // Search input handler with debounce
      let debounceTimer = null;
      searchInput.addEventListener('input', (e) => {{
        clearTimeout(debounceTimer);
        debounceTimer = setTimeout(() => {{
          currentQuery = e.target.value;
          updateGrid();
        }}, 80);
      }});

      // Sort change handler
      sortSelect.addEventListener('change', (e) => {{
        currentSort = e.target.value;
        updateGrid();
      }});

      // Filter button click handler
      filterBtns.forEach(btn => {{
        btn.addEventListener('click', () => {{
          filterBtns.forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
          currentFilter = btn.dataset.filter;
          updateGrid();
        }});
      }});

      // Reset handler
      function resetAll() {{
        currentFilter = 'all';
        currentQuery = '';
        currentSort = 'ep-asc';
        searchInput.value = '';
        sortSelect.value = 'ep-asc';
        filterBtns.forEach(b => {{
          if (b.dataset.filter === 'all') b.classList.add('active');
          else b.classList.remove('active');
        }});
        updateGrid();
      }}

      if (resetBtn) resetBtn.addEventListener('click', resetAll);
      if (noResultsResetBtn) noResultsResetBtn.addEventListener('click', resetAll);

      // Initial run
      updateGrid();
    }});
  </script>

</body>
</html>
"""

index_path = os.path.join(DOCS_DIR, "index.html")
with open(index_path, "w", encoding="utf-8") as f:
    f.write(index_html)
print("Updated top index page and story pages for all episodes:", index_path)
