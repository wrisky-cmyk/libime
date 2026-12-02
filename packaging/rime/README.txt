wbx 五笔码表 for Rime (小狼毫 / 鼠须管 / 中州韵)

安装（Windows 小狼毫）
1. 开始菜单 → 【小狼毫】用户文件夹
2. 把 wbx.dict.yaml 和 wbx.schema.yaml 复制进去
3. 开始菜单 → 【小狼毫】输入法设定 → 勾选「五笔(wbx)」
4. 开始菜单 → 【小狼毫】重新部署

验证
- 输入 skny 应出「可以」
- 输入 dddy 应出「夸夸而谈」
- 按 F4 或 Ctrl+` 切换方案

注意
- 依赖 pinyin_simp（z 键拼音反查）。没有它请删掉 schema 里的
  dependencies 和 reverse_lookup 段。
- 权重来源：通用词频表命中 47468 条，其余为 0。权重 0 的词仍会出现，
  只是同码时排在后面；12523 条新增词独占码位，不受影响。
