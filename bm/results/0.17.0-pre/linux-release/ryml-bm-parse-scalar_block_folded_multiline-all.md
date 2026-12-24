## parse benchmark: scalar_block_folded_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_block_folded_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_block_folded_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_block_folded_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_block_folded_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_block_folded_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_folded_multiline: MB/s](./ryml-bm-parse-scalar_block_folded_multiline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_block_folded_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_folded_multiline: CPU time](./ryml-bm-parse-scalar_block_folded_multiline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_block_folded_multiline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                        parse benchmark: scalar_block_folded_multiline                                       |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   | 1726.84 |  55.54x | 5454.47% |          0.04 |       0.02x |     -98.20% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  867.48 |  27.90x | 2690.30% |          0.08 |       0.04x |     -96.42% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     | 1710.31 |  55.01x | 5401.30% |          0.04 |       0.02x |     -98.18% |
| ryml_yaml_ievt_resize_inplace_reuse              |  574.90 |  18.49x | 1749.18% |          0.13 |       0.05x |     -94.59% |
| ryml_yaml_ievt_resize_inplace_reserve            |  580.56 |  18.67x | 1767.41% |          0.13 |       0.05x |     -94.64% |
| ryml_yaml_ievt_resize_inplace                    |  290.45 |   9.34x |  834.25% |          0.25 |       0.11x |     -89.30% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve | 1698.85 |  54.64x | 5364.41% |          0.04 |       0.02x |     -98.17% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  559.80 |  18.01x | 1700.62% |          0.13 |       0.06x |     -94.45% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   | 1701.32 |  54.72x | 5372.38% |          0.04 |       0.02x |     -98.17% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  577.84 |  18.59x | 1758.63% |          0.13 |       0.05x |     -94.62% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  563.05 |  18.11x | 1711.07% |          0.13 |       0.06x |     -94.48% |
| ryml_yaml_ievt_noresize_inplace                  |  288.40 |   9.28x |  827.66% |          0.25 |       0.11x |     -89.22% |
| ryml_yaml_tree_inplace_nofilter_reserve          | 1684.46 |  54.18x | 5318.14% |          0.04 |       0.02x |     -98.15% |
| ryml_yaml_tree_inplace_nofilter                  | 1658.20 |  53.34x | 5233.66% |          0.04 |       0.02x |     -98.13% |
| ryml_yaml_tree_inplace_reuse_reserve             |  575.21 |  18.50x | 1750.20% |          0.13 |       0.05x |     -94.60% |
| ryml_yaml_tree_inplace_reuse                     |  575.43 |  18.51x | 1750.90% |          0.13 |       0.05x |     -94.60% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    | 1683.19 |  54.14x | 5314.05% |          0.04 |       0.02x |     -98.15% |
| ryml_yaml_tree_inplace_reuse_nofilter            | 1680.12 |  54.04x | 5304.16% |          0.04 |       0.02x |     -98.15% |
| ryml_yaml_tree_inplace_reserve                   |  575.05 |  18.50x | 1749.66% |          0.13 |       0.05x |     -94.59% |
| ryml_yaml_tree_inplace                           |  572.93 |  18.43x | 1742.87% |          0.13 |       0.05x |     -94.57% |
| ryml_yaml_tree_arena_nofilter_reserve            | 1635.55 |  52.61x | 5160.83% |          0.04 |       0.02x |     -98.10% |
| ryml_yaml_tree_arena_nofilter                    | 1615.35 |  51.96x | 5095.83% |          0.04 |       0.02x |     -98.08% |
| ryml_yaml_tree_arena_reuse_reserve               |  570.59 |  18.35x | 1735.33% |          0.13 |       0.05x |     -94.55% |
| ryml_yaml_tree_arena_reuse                       |  571.03 |  18.37x | 1736.75% |          0.13 |       0.05x |     -94.56% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      | 1630.77 |  52.45x | 5145.45% |          0.04 |       0.02x |     -98.09% |
| ryml_yaml_tree_arena_reuse_nofilter              | 1613.93 |  51.91x | 5091.29% |          0.04 |       0.02x |     -98.07% |
| ryml_yaml_tree_arena_reserve                     |  570.46 |  18.35x | 1734.90% |          0.13 |       0.05x |     -94.55% |
| ryml_yaml_tree_arena                             |  568.38 |  18.28x | 1728.23% |          0.13 |       0.05x |     -94.53% |
| libyaml_arena                                    |  171.69 |   5.52x |  452.25% |          0.42 |       0.18x |     -81.89% |
| libyaml_arena_reuse                              |  171.46 |   5.52x |  451.51% |          0.42 |       0.18x |     -81.87% |
| libfyaml_arena                                   |  186.01 |   5.98x |  498.30% |          0.39 |       0.17x |     -83.29% |
| yamlcpp_arena                                    |   31.09 |   1.00x |    0.00% |          2.33 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

