# yori · 纯文字原创二次元人物设定源代码

**yori — an original text-only anime character design specification.**

yori 是本仓库作者**从零创作的原创二次元人物**。这份仓库以纯文字参数记录她的完整形象设定：姓名、气质、身高体型、五官、发色发型、服装剪裁、面料、颜色、配饰数量、姿态与表情。

文字参数是角色设定本体；`assets/` 下附 yori 的立绘与三视图，作为这份原创设定的视觉资料。

## 原创声明

- **yori 为原创角色**：姓名、身份、外形、服装结构、配饰件数、姿态与表情均从零构思，并用文字逐项写出。
- 本仓库是 yori 人物设定的**首发与唯一真源**；所有参数以 `character_canon.py` 为准。
- 设定文本、参数表与导出的 JSON 都是这份原创文字设定的组成部分。

[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

---

## 文件结构

| 文件 | 作用 |
|---|---|
| `character_canon.py` | **唯一真源与参数导出器**：人物、发型、五官、身形、三层上衣、裤、手套、靴、配饰、姿态、表情、不变量与数量规范；只用 Python 标准库 |
| `exports/character_parameters_en.txt` | 由源码导出的英文人物设定参数表（含服饰规范与数量规范） |
| `exports/outfit_and_count_spec.txt` | 可单独引用的服饰规范与数量规范 |
| `exports/character_canon.json` | 同一份设定的机器可读 JSON 导出 |
| `assets/yori_full_body.jpg` | yori 角色立绘（832×1216） |
| `assets/yori_three_view_sheet.jpg` | yori 三视图（1536×864） |
| `LICENSE` | CC BY-NC-SA 4.0 官方英文法律文本（未修改） |

---

## 设计方法：从零纯文字定义

yori 的设定按以下顺序从零写成：

1. **身份与气质**：成年女性、气质中性；冷淡、疏离、骄傲、从容、克制、寡言。
2. **比例与体型**：175 cm、约七头身；高挑纤细、肩窄腰细、长直腿、偏瘦但线条舒展。
3. **面部与头发**：浅香槟桃金日系二次元羽毛碎短发、眉眼露出的轻薄刘海、狭长半垂的琥珀金棕眼、冷白瓷肌。
4. **颜色与材质**：暖象牙白哑光棉、冷银灰褐微缎光、深石墨灰褐哑光机能布、纯黑、拉丝银。
5. **服装结构与配饰数量**：三层上衣、束脚裤、单腰带、单包、半指手套、厚底扣带靴——件数和位置都是设计参数本身。
6. **姿态与表情**：标志性的从容迈步姿势，以及三种表情预设。
7. **整理导出**：运行 `character_canon.py`，把设定整理成可阅读的英文人物参数表与机器可读的 JSON。

---

## “单包”数量规则

yori 的原始文字设定明确规定了配饰数量：**全角色只有一只包，而且只挂在左胯。**

- `ACCESSORIES` 里只有一个 `hip_pouch`，`count=1`；
- `placement` 明确是 **character's LEFT hip only**：正面看在观众右侧，背面看在观众左侧；
- `INVARIANTS["total_bags_in_character_design"] == 1`；
- `validate()` 断言整个角色设计只有一只包；若把 `count` 改成其他数字会直接抛错；
- 导出的 `COUNT SPECIFICATION` 也明确写出“右侧髋部空着、没有第二只包、没有多余带子”。

同样的显式约束也存在于三层上衣、单腰带、仅项链为首饰、全黑半指手套、深色束脚裤等字段。

---

## 当前 canon 摘要

| 项 | 参数值 |
|---|---|
| 姓名 | **yori**（小写正式角色名，写入 `BODY.name`、`INVARIANTS["character_name"]` 与导出文本） |
| 身份 | 成年女性，气质中性 |
| 身高 / 比例 | 175 cm，约七头身 |
| 体型 | 高挑纤细，肩窄腰细，长直腿，偏瘦但线条舒展；肌肉不夸张，胸部小巧 |
| 气质 | 冷淡、疏离、骄傲、从容、克制、寡言；默认不笑 |
| 发色 | 明亮暖浅香槟桃金，带清晰蜜桃金高光 |
| 发型 | 日系二次元的短羽毛剪：短、轻、碎、层次分明；颅顶贴头不鼓，两侧到下颌附近，后颈收窄；直而微乱，发丝分明，颊侧耳侧少数发尾轻翘 |
| 刘海 | 略偏分，隐约露一点额头；薄、碎、参差的透眉眼刘海，止于眉毛上方；正面与四分之三侧脸都能看见两眼与眉毛 |
| 眼睛 | 狭长、半垂眼睑；暖金棕色琥珀瞳，睫毛纤细，虹膜通透带柔和高光 |
| 脸 | 白皙通透瓷肌，淡淡蜜桃腮红；小嘴闭合，唇线微抿；无表情时冷淡，不凶不哭 |
| 内层 | 哑光纯黑细针织薄丝高领长袖打底，贴身，平滑闭合高领，无镂空、无亮面、无胸带结构 |
| 中层 | 冷银灰褐（silvery-taupe）缎面衬衫，经典尖领，深 V 敞开，前襟小扣，衣身略修身，束进裤腰 |
| 外层 | 暖象牙白哑光纯棉宽松外套，衣长到胯；大披肩斗篷领外翻落在双肩，背后为干净的方形水手领片；前襟敞开、简单单排浅色大圆扣；两只大灯笼袖收进宽袖口；两袖都带极淡的灰白色等高线涡纹 |
| 下装 | 深石墨灰褐（deep graphite-taupe）高腰机能束脚裤，明显比外套深；胯腿宽松、脚踝收窄，宽黑束脚带；膝踝自然大褶；两条大腿外侧各一条细长竖向银灰拉链 |
| 腰带 | 仅一条窄黑织带腰带，长方形拉丝银灰快拆扣 |
| 包 | **全角色只有一只**：哑光黑小号方形翻盖包，银扣挂件，仅挂**左胯**；右胯空 |
| 手套 | 全黑贴身半指手套，每只手背仅一个浅色小菱形镂空；无白拼片、无十字绑带、无护甲 |
| 靴 | 黑色哑光皮厚底中筒作战靴，圆头，粗厚锯齿底；每只两条宽横带配小银方扣 |
| 五金 | 全部拉丝银 |
| 标志性姿势 | 从容迈步定格：左腿在前全脚掌落地，右腿在后脚跟轻抬；左臂弯，左手轻搭左胯小包上方，手指自然垂落；右臂自然下垂，指尖放松 |
| 三个表情 | ① 正面冷淡审视、闭嘴；② 头略偏向她的右肩、斜睨、极浅的似笑非笑；③ 头略低侧、闭眼、倦怠放松 |

---

## 角色视觉资料

### 立绘

![yori 角色立绘](assets/yori_full_body.jpg)

### 三视图

![yori 三视图](assets/yori_three_view_sheet.jpg)

---

## 快速开始

环境：任意 Python 3.10+，**零第三方依赖**。

```bash
# 1) 输出完整英文人物设定参数表
python character_canon.py

# 2) 只输出服饰规范 + 数量规范
python character_canon.py --spec-only

# 3) 导出机器可读 canon
python character_canon.py --json

# 4) 校验不变量（任何命令运行前都会先 validate）
python character_canon.py --spec-only
```

Windows 下若 `python` 不在 PATH，可用自己的 Python 可执行文件，例如：

```powershell
py -3 character_canon.py --spec-only
```

### 重新导出 `exports/`

```python
from pathlib import Path
import json
import character_canon as c

c.validate()
out = Path("exports")
out.mkdir(exist_ok=True)
(out / "character_parameters_en.txt").write_text(c.compose_character_en() + "\n", encoding="utf-8")
(out / "outfit_and_count_spec.txt").write_text(
    c.compose_outfit_spec() + "\n\n" + c.compose_count_spec() + "\n",
    encoding="utf-8",
)
(out / "character_canon.json").write_text(
    json.dumps(c.export_canon(), ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
```

---

## 导出的参数文本怎么用

- `exports/character_parameters_en.txt` 是 yori 的英文人物参数表，包含身份、发型、五官、体型、三层上衣、下装、手套、靴、配饰、数量规范与标志姿态，可作为设定档案、翻译底稿或与其他创作者交流的纯文字设定。
- `exports/outfit_and_count_spec.txt` 可单独引用，用于核对服装结构和配饰件数。
- `exports/character_canon.json` 供其他程序读取同一份设定数据。
- 所有版本以 `character_canon.py` 为准；导出文本只是同一份参数的阅读格式。

---

## 设定优先级 / 一致性规则

1. **造型总纲**：以 `character_canon.py` 中的 canon 为准——单包位于左胯、外套/裤/手套/靴的轮廓、标志姿态均在源码中定义。
2. **发型规范**：`Hair` 数据为唯一标准——日系二次元短羽毛剪，短、直而微乱、碎剪层次、眉眼露出、暖香槟桃金。
3. **颜色与材质参数**：外套暖象牙白哑光棉、衬衫冷银灰褐微缎光、打底哑光黑、裤深石墨灰褐哑光机能布、五金拉丝银。
4. **两袖暗纹**：本 canon 定义为双袖均有淡等高线涡纹；如需改为“仅左袖”，同步修改 `OUTER.construction`、`INVARIANTS` 与数量/服饰规范。

---

## 修改流程

1. 只改 `character_canon.py` 中对应字段（如 `Hair`、`OUTER`、`ACCESSORIES`）。
2. 运行 `python character_canon.py --spec-only`，`validate()` 会自动检查已知约束。
3. 重新导出 `exports/` 下的三个文件；不要直接修改导出产物。
4. 若要新增设计规则，在 `INVARIANTS` 加键、在 `validate()` 加断言，并在 `compose_outfit_spec()` / `compose_count_spec()` 中加入对应的正向描述。

---

## 许可与署名 · License & Attribution

**版权与署名**：© 2026 yori 的创作者（GitHub: `@1fyori070321-hue`）

除另有注明外，本仓库的全部原创内容——包括 `character_canon.py` 及其导出文件、角色设定文本、`assets/` 下的立绘与三视图以及本文档——均采用：

**Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International（CC BY-NC-SA 4.0，知识共享 署名-非商业性使用-相同方式共享 4.0 国际）**

- 许可摘要：<https://creativecommons.org/licenses/by-nc-sa/4.0/>
- 完整法律文本：见仓库根目录 [`LICENSE`](LICENSE)，或 <https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en>
- 官方纯文本来源：<https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.txt>

### 你可以

- **共享**：以任何媒介或格式复制、发行、公开传播本作品；
- **改编**：混合、转换、基于本作品再创作（包括修改发型、服装、设定文本、代码等）。

### 你必须遵守

1. **署名 Attribution**：注明原作者（yori 的创作者）、保留版权声明、附上许可链接并说明是否作出修改；不得暗示原作者为你背书。
2. **非商业性使用 NonCommercial**：不得将本作品或改编作品用于商业目的（销售、付费产品、商业服务、商业宣传等），除非另行取得版权人许可。
3. **相同方式共享 ShareAlike**：若你分享改编作品，必须以 CC BY-NC-SA 4.0 或兼容许可发布，不得附加限制他人权利的条款。
4. 不得使用法律技术措施限制他人依法使用本作品。

本许可不授予专利权、商标权，也不提供任何担保。以上为便于理解的摘要，不替代 [`LICENSE`](LICENSE) 中的完整法律文本。

> **关于软件代码的提醒**：Creative Commons 官方通常不建议把 CC 许可用于软件代码。按项目作者的意愿，本仓库目前统一采用 CC BY-NC-SA 4.0；如果日后将 `character_canon.py` 作为正式软件包发布，建议考虑代码采用软件许可（如 MIT/Apache-2.0），角色设定与文本继续采用 CC BY-NC-SA 4.0 的双许可方案。以上不是法律意见。
