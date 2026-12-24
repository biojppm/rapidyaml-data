## parse benchmark: invNames

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-invNames-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-invNames-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: invNames

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-invNames-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-invNames-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invNames: MB/s](./ryml-bm-parse-invNames-all-mega_bytes_per_second.png)](./ryml-bm-parse-invNames-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invNames: CPU time](./ryml-bm-parse-invNames-all-cpu_time_ms.png)](./ryml-bm-parse-invNames-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: invNames                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  206.69 |  31.93x | 3092.99% |        134.06 |       0.03x |     -96.87% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  115.50 |  17.84x | 1684.35% |        239.89 |       0.06x |     -94.40% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  208.16 |  32.16x | 3115.84% |        133.10 |       0.03x |     -96.89% |
| ryml_yaml_ievt_resize_inplace_reuse              |  206.95 |  31.97x | 3097.01% |        133.89 |       0.03x |     -96.87% |
| ryml_yaml_ievt_resize_inplace_reserve            |  207.37 |  32.04x | 3103.57% |        133.61 |       0.03x |     -96.88% |
| ryml_yaml_ievt_resize_inplace                    |  115.36 |  17.82x | 1682.15% |        240.18 |       0.06x |     -94.39% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  217.60 |  33.62x | 3261.66% |        127.33 |       0.03x |     -97.03% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   82.18 |  12.70x | 1169.55% |        337.16 |       0.08x |     -92.12% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  216.70 |  33.48x | 3247.71% |        127.86 |       0.03x |     -97.01% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  215.46 |  33.29x | 3228.52% |        128.60 |       0.03x |     -97.00% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  216.55 |  33.45x | 3245.40% |        127.95 |       0.03x |     -97.01% |
| ryml_yaml_ievt_noresize_inplace                  |  109.69 |  16.95x | 1594.52% |        252.60 |       0.06x |     -94.10% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  196.26 |  30.32x | 2931.89% |        141.18 |       0.03x |     -96.70% |
| ryml_yaml_tree_inplace_nofilter                  |  181.74 |  28.08x | 2707.66% |        152.45 |       0.04x |     -96.44% |
| ryml_yaml_tree_inplace_reuse_reserve             |  197.84 |  30.56x | 2956.37% |        140.05 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace_reuse                     |  196.94 |  30.42x | 2942.49% |        140.69 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  197.68 |  30.54x | 2953.80% |        140.17 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  197.91 |  30.57x | 2957.34% |        140.00 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace_reserve                   |  195.22 |  30.16x | 2915.87% |        141.93 |       0.03x |     -96.68% |
| ryml_yaml_tree_inplace                           |  178.61 |  27.59x | 2659.21% |        155.13 |       0.04x |     -96.38% |
| ryml_yaml_tree_arena_nofilter_reserve            |  190.77 |  29.47x | 2847.07% |        145.24 |       0.03x |     -96.61% |
| ryml_yaml_tree_arena_nofilter                    |  176.68 |  27.29x | 2629.47% |        156.82 |       0.04x |     -96.34% |
| ryml_yaml_tree_arena_reuse_reserve               |  191.65 |  29.61x | 2860.69% |        144.57 |       0.03x |     -96.62% |
| ryml_yaml_tree_arena_reuse                       |  192.46 |  29.73x | 2873.22% |        143.97 |       0.03x |     -96.64% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  192.91 |  29.80x | 2880.20% |        143.63 |       0.03x |     -96.64% |
| ryml_yaml_tree_arena_reuse_nofilter              |  177.17 |  27.37x | 2636.94% |        156.39 |       0.04x |     -96.35% |
| ryml_yaml_tree_arena_reserve                     |  191.27 |  29.55x | 2854.83% |        144.86 |       0.03x |     -96.62% |
| ryml_yaml_tree_arena                             |  177.15 |  27.37x | 2636.70% |        156.41 |       0.04x |     -96.35% |
| libyaml_arena                                    |   51.50 |   7.96x |  695.61% |        538.00 |       0.13x |     -87.43% |
| libyaml_arena_reuse                              |   51.47 |   7.95x |  695.11% |        538.34 |       0.13x |     -87.42% |
| libfyaml_arena                                   |   22.22 |   3.43x |  243.24% |       1247.05 |       0.29x |     -70.87% |
| yamlcpp_arena                                    |    6.47 |   1.00x |    0.00% |       4280.40 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

