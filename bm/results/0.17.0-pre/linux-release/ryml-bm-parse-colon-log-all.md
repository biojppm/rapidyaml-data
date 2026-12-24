## parse benchmark: colon-log

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-colon-log-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-colon-log-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: colon-log

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-colon-log-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-colon-log-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-log: MB/s](./ryml-bm-parse-colon-log-all-mega_bytes_per_second.png)](./ryml-bm-parse-colon-log-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-log: CPU time](./ryml-bm-parse-colon-log-all-cpu_time_ms.png)](./ryml-bm-parse-colon-log-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: colon-log                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  416.15 |  31.90x | 3089.95% |          7.36 |       0.03x |     -96.87% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  214.24 |  16.42x | 1542.20% |         14.30 |       0.06x |     -93.91% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  422.80 |  32.41x | 3140.91% |          7.25 |       0.03x |     -96.91% |
| ryml_yaml_ievt_resize_inplace_reuse              |  409.81 |  31.41x | 3041.32% |          7.48 |       0.03x |     -96.82% |
| ryml_yaml_ievt_resize_inplace_reserve            |  413.31 |  31.68x | 3068.17% |          7.41 |       0.03x |     -96.84% |
| ryml_yaml_ievt_resize_inplace                    |  209.85 |  16.09x | 1508.56% |         14.60 |       0.06x |     -93.78% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  429.07 |  32.89x | 3188.96% |          7.14 |       0.03x |     -96.96% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  140.40 |  10.76x |  976.25% |         21.82 |       0.09x |     -90.71% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  420.03 |  32.20x | 3119.67% |          7.29 |       0.03x |     -96.89% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  427.54 |  32.77x | 3177.27% |          7.17 |       0.03x |     -96.95% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  419.88 |  32.19x | 3118.52% |          7.30 |       0.03x |     -96.89% |
| ryml_yaml_ievt_noresize_inplace                  |  215.04 |  16.48x | 1548.34% |         14.25 |       0.06x |     -93.93% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  419.44 |  32.15x | 3115.18% |          7.30 |       0.03x |     -96.89% |
| ryml_yaml_tree_inplace_nofilter                  |  414.97 |  31.81x | 3080.89% |          7.38 |       0.03x |     -96.86% |
| ryml_yaml_tree_inplace_reuse_reserve             |  419.57 |  32.16x | 3116.14% |          7.30 |       0.03x |     -96.89% |
| ryml_yaml_tree_inplace_reuse                     |  415.75 |  31.87x | 3086.86% |          7.37 |       0.03x |     -96.86% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  420.33 |  32.22x | 3122.02% |          7.29 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  421.17 |  32.28x | 3128.46% |          7.27 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reserve                   |  421.28 |  32.29x | 3129.30% |          7.27 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace                           |  421.47 |  32.31x | 3130.69% |          7.27 |       0.03x |     -96.90% |
| ryml_yaml_tree_arena_nofilter_reserve            |  407.90 |  31.27x | 3026.69% |          7.51 |       0.03x |     -96.80% |
| ryml_yaml_tree_arena_nofilter                    |  405.50 |  31.08x | 3008.29% |          7.56 |       0.03x |     -96.78% |
| ryml_yaml_tree_arena_reuse_reserve               |  406.13 |  31.13x | 3013.15% |          7.54 |       0.03x |     -96.79% |
| ryml_yaml_tree_arena_reuse                       |  405.76 |  31.10x | 3010.29% |          7.55 |       0.03x |     -96.78% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  402.40 |  30.85x | 2984.58% |          7.61 |       0.03x |     -96.76% |
| ryml_yaml_tree_arena_reuse_nofilter              |  404.53 |  31.01x | 3000.88% |          7.57 |       0.03x |     -96.78% |
| ryml_yaml_tree_arena_reserve                     |  396.13 |  30.36x | 2936.48% |          7.73 |       0.03x |     -96.71% |
| ryml_yaml_tree_arena                             |  402.16 |  30.83x | 2982.73% |          7.62 |       0.03x |     -96.76% |
| libyaml_arena                                    |   98.98 |   7.59x |  658.72% |         30.95 |       0.13x |     -86.82% |
| libyaml_arena_reuse                              |  100.27 |   7.69x |  668.63% |         30.55 |       0.13x |     -86.99% |
| libfyaml_arena                                   |  183.87 |  14.09x | 1309.46% |         16.66 |       0.07x |     -92.91% |
| yamlcpp_arena                                    |   13.05 |   1.00x |    0.00% |        234.83 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

