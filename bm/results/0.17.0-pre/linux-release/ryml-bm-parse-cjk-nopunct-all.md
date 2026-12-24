## parse benchmark: cjk-nopunct

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-cjk-nopunct-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-cjk-nopunct-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: cjk-nopunct

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-cjk-nopunct-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-cjk-nopunct-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-nopunct: MB/s](./ryml-bm-parse-cjk-nopunct-all-mega_bytes_per_second.png)](./ryml-bm-parse-cjk-nopunct-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-nopunct: CPU time](./ryml-bm-parse-cjk-nopunct-all-cpu_time_ms.png)](./ryml-bm-parse-cjk-nopunct-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: cjk-nopunct                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  341.72 |  29.28x | 2828.31% |          0.93 |       0.03x |     -96.59% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  176.46 |  15.12x | 1412.17% |          1.80 |       0.07x |     -93.39% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  367.57 |  31.50x | 3049.78% |          0.86 |       0.03x |     -96.83% |
| ryml_yaml_ievt_resize_inplace_reuse              |  368.30 |  31.56x | 3056.11% |          0.86 |       0.03x |     -96.83% |
| ryml_yaml_ievt_resize_inplace_reserve            |  368.03 |  31.54x | 3053.76% |          0.86 |       0.03x |     -96.83% |
| ryml_yaml_ievt_resize_inplace                    |  187.40 |  16.06x | 1505.86% |          1.69 |       0.06x |     -93.77% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  380.98 |  32.65x | 3164.70% |          0.83 |       0.03x |     -96.94% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  126.72 |  10.86x |  985.94% |          2.50 |       0.09x |     -90.79% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  380.05 |  32.57x | 3156.75% |          0.83 |       0.03x |     -96.93% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  378.90 |  32.47x | 3146.95% |          0.84 |       0.03x |     -96.92% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  380.54 |  32.61x | 3161.01% |          0.83 |       0.03x |     -96.93% |
| ryml_yaml_ievt_noresize_inplace                  |  190.69 |  16.34x | 1534.11% |          1.66 |       0.06x |     -93.88% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  366.35 |  31.39x | 3039.39% |          0.87 |       0.03x |     -96.81% |
| ryml_yaml_tree_inplace_nofilter                  |  365.34 |  31.31x | 3030.67% |          0.87 |       0.03x |     -96.81% |
| ryml_yaml_tree_inplace_reuse_reserve             |  367.35 |  31.48x | 3047.92% |          0.86 |       0.03x |     -96.82% |
| ryml_yaml_tree_inplace_reuse                     |  367.72 |  31.51x | 3051.08% |          0.86 |       0.03x |     -96.83% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  366.26 |  31.39x | 3038.58% |          0.87 |       0.03x |     -96.81% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  367.80 |  31.52x | 3051.82% |          0.86 |       0.03x |     -96.83% |
| ryml_yaml_tree_inplace_reserve                   |  367.50 |  31.49x | 3049.18% |          0.86 |       0.03x |     -96.82% |
| ryml_yaml_tree_inplace                           |  366.48 |  31.40x | 3040.45% |          0.87 |       0.03x |     -96.82% |
| ryml_yaml_tree_arena_nofilter_reserve            |  358.98 |  30.76x | 2976.20% |          0.88 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_nofilter                    |  359.08 |  30.77x | 2977.09% |          0.88 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_reuse_reserve               |  359.65 |  30.82x | 2981.95% |          0.88 |       0.03x |     -96.76% |
| ryml_yaml_tree_arena_reuse                       |  360.19 |  30.87x | 2986.60% |          0.88 |       0.03x |     -96.76% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  359.26 |  30.79x | 2978.64% |          0.88 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_reuse_nofilter              |  359.16 |  30.78x | 2977.72% |          0.88 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_reserve                     |  360.03 |  30.85x | 2985.18% |          0.88 |       0.03x |     -96.76% |
| ryml_yaml_tree_arena                             |  359.68 |  30.82x | 2982.20% |          0.88 |       0.03x |     -96.76% |
| libyaml_arena                                    |  128.85 |  11.04x | 1004.12% |          2.46 |       0.09x |     -90.94% |
| libyaml_arena_reuse                              |  131.99 |  11.31x | 1031.07% |          2.40 |       0.09x |     -91.16% |
| libfyaml_arena                                   |    2.02 |   0.17x |  -82.67% |        156.92 |       5.77x |     477.19% |
| yamlcpp_arena                                    |   11.67 |   1.00x |    0.00% |         27.19 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

