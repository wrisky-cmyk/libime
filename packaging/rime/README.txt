wbx 五笔码表 for Rime (小狼毫 / 鼠须管 / 中州韵)

安装（Windows 小狼毫）
1. 开始菜单 → 【小狼毫】用户文件夹
2. 把 wbx.dict.yaml 和 wbx.schema.yaml 复制进去
3. 开始菜单 → 【小狼毫】输入法设定 → 勾选「五笔(wbx)」
4. 开始菜单 → 【小狼毫】重新部署

验证
- 输入 skny 应出「可以」
- 输入 dddy 应出「夸夸而谈」
- 有候选时按 ; 选第 2 个、按 ' 选第 3 个
- 按 F4 或 Ctrl+` 切换方案
- Ctrl+g 切换 常用字/增廣字集；敲 z+拼音反查（需 pinyin_simp）

注意
- 依赖 pinyin_simp（z 键拼音反查）。小狼毫安装包通常不含此方案，需另行
  安装：开始菜单 →【小狼毫】输入法设定 → 获取更多输入方案 → 袖珍简化字
  拼音（pinyin-simp）；或用东风破 rime-install.bat pinyin-simp。装好后
  %AppData%\Rime（或安装目录 data\）下应有 pinyin_simp.dict.yaml 和
  pinyin_simp.schema.yaml，重新部署后 z+拼音即可反查。
- 若不需要 z 反查、且没有 pinyin_simp：删掉 schema 里的 dependencies 和
  reverse_lookup 段即可，五笔输入不受影响。
- z 拼音反查的结束后缀已从 ' 改为 /（因为 ' 已用作三选键），
  即 z + 拼音 + / 结束反查；不按 / 直接选字亦可。
- 权重来源：通用词频表命中 48037 条，其余为 0。权重 0 的词仍会出现，
  只是同码时排在后面；新增词多数独占码位，不受影响。
- 通用词频表对部分高频单字的排名严重失真（如「和」「了」「中」「为」
  被排到数万名），导致其权重远低于实际使用频率。已对 web 词频前 1000
  中偏差超过 20 倍的 42 个单字，按 web+jieba 双源保守排名重算权重
  （公式仍为 2e8/(rank+10)，脚本 .work/fix_freq_mismatch.py）。

重新生成 wbx.dict.yaml
脚本直接读 data/wbx-plus-*.tar.zst，clone 后不需要任何外部文件：

  cd packaging/rime
  ./wbx2rime.py 0 wbx.dict.yaml

参数依次为：词条上限（0 = 全部）、输出路径、源表（可省略，默认取仓库里的
tar.zst）、词频表（可省略；省略后全部权重为 0，不影响出词，只影响同码排序）。

当前 wbx.dict.yaml 为 136357 条，与词典产物一致。
