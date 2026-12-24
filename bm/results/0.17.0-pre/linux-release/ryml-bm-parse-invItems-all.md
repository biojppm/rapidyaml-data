## parse benchmark: invItems

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-invItems-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-invItems-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: invItems

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-invItems-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-invItems-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invItems: MB/s](./ryml-bm-parse-invItems-all-mega_bytes_per_second.png)](./ryml-bm-parse-invItems-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invItems: CPU time](./ryml-bm-parse-invItems-all-cpu_time_ms.png)](./ryml-bm-parse-invItems-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: invItems                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  172.96 |  32.39x | 3139.30% |        322.51 |       0.03x |     -96.91% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  116.23 |  21.77x | 2076.76% |        479.93 |       0.05x |     -95.41% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  174.45 |  32.67x | 3167.18% |        319.75 |       0.03x |     -96.94% |
| ryml_yaml_ievt_resize_inplace_reuse              |  174.09 |  32.60x | 3160.35% |        320.42 |       0.03x |     -96.93% |
| ryml_yaml_ievt_resize_inplace_reserve            |  174.75 |  32.73x | 3172.76% |        319.21 |       0.03x |     -96.94% |
| ryml_yaml_ievt_resize_inplace                    |  116.30 |  21.78x | 2078.10% |        479.64 |       0.05x |     -95.41% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  195.32 |  36.58x | 3557.96% |        285.59 |       0.03x |     -97.27% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   97.44 |  18.25x | 1724.81% |        572.49 |       0.05x |     -94.52% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  197.13 |  36.92x | 3591.96% |        282.96 |       0.03x |     -97.29% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  196.94 |  36.88x | 3588.40% |        283.24 |       0.03x |     -97.29% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  194.99 |  36.52x | 3551.73% |        286.08 |       0.03x |     -97.26% |
| ryml_yaml_ievt_noresize_inplace                  |   97.53 |  18.27x | 1726.64% |        571.92 |       0.05x |     -94.53% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  169.30 |  31.71x | 3070.71% |        329.48 |       0.03x |     -96.85% |
| ryml_yaml_tree_inplace_nofilter                  |  157.83 |  29.56x | 2855.83% |        353.44 |       0.03x |     -96.62% |
| ryml_yaml_tree_inplace_reuse_reserve             |  168.96 |  31.64x | 3064.31% |        330.15 |       0.03x |     -96.84% |
| ryml_yaml_tree_inplace_reuse                     |  169.04 |  31.66x | 3065.76% |        330.00 |       0.03x |     -96.84% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  169.97 |  31.83x | 3083.15% |        328.20 |       0.03x |     -96.86% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  169.37 |  31.72x | 3072.09% |        329.34 |       0.03x |     -96.85% |
| ryml_yaml_tree_inplace_reserve                   |  159.50 |  29.87x | 2887.20% |        349.72 |       0.03x |     -96.65% |
| ryml_yaml_tree_inplace                           |  147.50 |  27.62x | 2662.32% |        378.19 |       0.04x |     -96.38% |
| ryml_yaml_tree_arena_nofilter_reserve            |  151.97 |  28.46x | 2746.19% |        367.05 |       0.04x |     -96.49% |
| ryml_yaml_tree_arena_nofilter                    |  138.45 |  25.93x | 2492.93% |        402.90 |       0.04x |     -96.14% |
| ryml_yaml_tree_arena_reuse_reserve               |  166.23 |  31.13x | 3013.24% |        335.56 |       0.03x |     -96.79% |
| ryml_yaml_tree_arena_reuse                       |  164.95 |  30.89x | 2989.20% |        338.18 |       0.03x |     -96.76% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  164.76 |  30.86x | 2985.75% |        338.55 |       0.03x |     -96.76% |
| ryml_yaml_tree_arena_reuse_nofilter              |  133.12 |  24.93x | 2393.03% |        419.05 |       0.04x |     -95.99% |
| ryml_yaml_tree_arena_reserve                     |  150.82 |  28.25x | 2724.56% |        369.86 |       0.04x |     -96.46% |
| ryml_yaml_tree_arena                             |  135.20 |  25.32x | 2431.99% |        412.60 |       0.04x |     -96.05% |
| libyaml_arena                                    |   44.24 |   8.28x |  728.49% |       1260.96 |       0.12x |     -87.93% |
| libyaml_arena_reuse                              |   45.35 |   8.49x |  749.35% |       1229.99 |       0.12x |     -88.23% |
| libfyaml_arena                                   |   16.97 |   3.18x |  217.77% |       3287.58 |       0.31x |     -68.53% |
| yamlcpp_arena                                    |    5.34 |   1.00x |    0.00% |      10446.94 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

