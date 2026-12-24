## parse benchmark: scalar_block_literal_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_block_literal_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_block_literal_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_block_literal_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_block_literal_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_block_literal_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_literal_multiline: MB/s](./ryml-bm-parse-scalar_block_literal_multiline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_block_literal_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_literal_multiline: CPU time](./ryml-bm-parse-scalar_block_literal_multiline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_block_literal_multiline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                       parse benchmark: scalar_block_literal_multiline                                       |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   | 1725.11 |  55.45x | 5444.80% |          0.04 |       0.02x |     -98.20% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  872.83 |  28.05x | 2705.44% |          0.08 |       0.04x |     -96.44% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     | 1725.87 |  55.47x | 5447.22% |          0.04 |       0.02x |     -98.20% |
| ryml_yaml_ievt_resize_inplace_reuse              |  584.59 |  18.79x | 1778.96% |          0.12 |       0.05x |     -94.68% |
| ryml_yaml_ievt_resize_inplace_reserve            |  584.23 |  18.78x | 1777.82% |          0.12 |       0.05x |     -94.67% |
| ryml_yaml_ievt_resize_inplace                    |  291.69 |   9.38x |  837.56% |          0.25 |       0.11x |     -89.33% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve | 1691.89 |  54.38x | 5338.03% |          0.04 |       0.02x |     -98.16% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  554.41 |  17.82x | 1681.97% |          0.13 |       0.06x |     -94.39% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   | 1690.54 |  54.34x | 5333.67% |          0.04 |       0.02x |     -98.16% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  579.40 |  18.62x | 1762.30% |          0.13 |       0.05x |     -94.63% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  576.28 |  18.52x | 1752.24% |          0.13 |       0.05x |     -94.60% |
| ryml_yaml_ievt_noresize_inplace                  |  289.38 |   9.30x |  830.10% |          0.25 |       0.11x |     -89.25% |
| ryml_yaml_tree_inplace_nofilter_reserve          | 1685.62 |  54.18x | 5317.88% |          0.04 |       0.02x |     -98.15% |
| ryml_yaml_tree_inplace_nofilter                  | 1661.14 |  53.39x | 5239.19% |          0.04 |       0.02x |     -98.13% |
| ryml_yaml_tree_inplace_reuse_reserve             |  515.03 |  16.55x | 1555.38% |          0.14 |       0.06x |     -93.96% |
| ryml_yaml_tree_inplace_reuse                     |  515.52 |  16.57x | 1556.97% |          0.14 |       0.06x |     -93.96% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    | 1687.28 |  54.23x | 5323.19% |          0.04 |       0.02x |     -98.16% |
| ryml_yaml_tree_inplace_reuse_nofilter            | 1689.45 |  54.30x | 5330.16% |          0.04 |       0.02x |     -98.16% |
| ryml_yaml_tree_inplace_reserve                   |  515.91 |  16.58x | 1558.24% |          0.14 |       0.06x |     -93.97% |
| ryml_yaml_tree_inplace                           |  512.94 |  16.49x | 1548.69% |          0.14 |       0.06x |     -93.93% |
| ryml_yaml_tree_arena_nofilter_reserve            | 1635.18 |  52.56x | 5155.75% |          0.04 |       0.02x |     -98.10% |
| ryml_yaml_tree_arena_nofilter                    | 1619.28 |  52.05x | 5104.64% |          0.04 |       0.02x |     -98.08% |
| ryml_yaml_tree_arena_reuse_reserve               |  511.19 |  16.43x | 1543.05% |          0.14 |       0.06x |     -93.91% |
| ryml_yaml_tree_arena_reuse                       |  512.67 |  16.48x | 1547.81% |          0.14 |       0.06x |     -93.93% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      | 1647.24 |  52.95x | 5194.50% |          0.04 |       0.02x |     -98.11% |
| ryml_yaml_tree_arena_reuse_nofilter              | 1609.95 |  51.75x | 5074.66% |          0.05 |       0.02x |     -98.07% |
| ryml_yaml_tree_arena_reserve                     |  510.15 |  16.40x | 1539.70% |          0.14 |       0.06x |     -93.90% |
| ryml_yaml_tree_arena                             |  508.22 |  16.33x | 1533.50% |          0.14 |       0.06x |     -93.88% |
| libyaml_arena                                    |  171.31 |   5.51x |  450.63% |          0.42 |       0.18x |     -81.84% |
| libyaml_arena_reuse                              |  171.11 |   5.50x |  449.97% |          0.42 |       0.18x |     -81.82% |
| libfyaml_arena                                   |  186.59 |   6.00x |  499.74% |          0.39 |       0.17x |     -83.33% |
| yamlcpp_arena                                    |   31.11 |   1.00x |    0.00% |          2.33 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

