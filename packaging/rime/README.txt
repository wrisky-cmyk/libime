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
- 权重来源：通用词频表命中 48037 条，其余为 0。权重 0 的词仍会出现，
  只是同码时排在后面；新增词多数独占码位，不受影响。

重新生成 wbx.dict.yaml
脚本直接读 data/wbx-plus-*.tar.zst，clone 后不需要任何外部文件：

  cd packaging/rime
  ./wbx2rime.py 0 wbx.dict.yaml

参数依次为：词条上限（0 = 全部）、输出路径、源表（可省略，默认取仓库里的
tar.zst）、词频表（可省略；省略后全部权重为 0，不影响出词，只影响同码排序）。

当前 wbx.dict.yaml 为 121264 条，与词典产物一致。
