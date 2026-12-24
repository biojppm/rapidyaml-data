## parse benchmark: scalar_plain_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_plain_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_plain_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_plain_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_plain_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_plain_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_plain_singleline: MB/s](./ryml-bm-parse-scalar_plain_singleline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_plain_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_plain_singleline: CPU time](./ryml-bm-parse-scalar_plain_singleline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_plain_singleline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                           parse benchmark: scalar_plain_singleline                                          |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  313.47 |  29.26x | 2826.37% |          0.01 |       0.03x |     -96.58% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  160.33 |  14.97x | 1396.76% |          0.03 |       0.07x |     -93.32% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  313.10 |  29.23x | 2822.91% |          0.01 |       0.03x |     -96.58% |
| ryml_yaml_ievt_resize_inplace_reuse              |  312.38 |  29.16x | 2816.14% |          0.01 |       0.03x |     -96.57% |
| ryml_yaml_ievt_resize_inplace_reserve            |  312.34 |  29.16x | 2815.79% |          0.01 |       0.03x |     -96.57% |
| ryml_yaml_ievt_resize_inplace                    |  158.86 |  14.83x | 1383.03% |          0.03 |       0.07x |     -93.26% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  330.89 |  30.89x | 2988.99% |          0.01 |       0.03x |     -96.76% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  106.75 |   9.97x |  896.58% |          0.04 |       0.10x |     -89.97% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  330.21 |  30.83x | 2982.61% |          0.01 |       0.03x |     -96.76% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  328.39 |  30.66x | 2965.59% |          0.01 |       0.03x |     -96.74% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  326.63 |  30.49x | 2949.21% |          0.01 |       0.03x |     -96.72% |
| ryml_yaml_ievt_noresize_inplace                  |  160.81 |  15.01x | 1401.18% |          0.03 |       0.07x |     -93.34% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  314.37 |  29.35x | 2834.78% |          0.01 |       0.03x |     -96.59% |
| ryml_yaml_tree_inplace_nofilter                  |  305.82 |  28.55x | 2754.97% |          0.02 |       0.04x |     -96.50% |
| ryml_yaml_tree_inplace_reuse_reserve             |  314.05 |  29.32x | 2831.76% |          0.01 |       0.03x |     -96.59% |
| ryml_yaml_tree_inplace_reuse                     |  314.02 |  29.31x | 2831.47% |          0.01 |       0.03x |     -96.59% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  316.14 |  29.51x | 2851.28% |          0.01 |       0.03x |     -96.61% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  317.03 |  29.60x | 2859.59% |          0.01 |       0.03x |     -96.62% |
| ryml_yaml_tree_inplace_reserve                   |  310.76 |  29.01x | 2801.03% |          0.02 |       0.03x |     -96.55% |
| ryml_yaml_tree_inplace                           |  302.00 |  28.19x | 2719.25% |          0.02 |       0.04x |     -96.45% |
| ryml_yaml_tree_arena_nofilter_reserve            |  314.62 |  29.37x | 2837.06% |          0.01 |       0.03x |     -96.60% |
| ryml_yaml_tree_arena_nofilter                    |  304.07 |  28.39x | 2738.56% |          0.02 |       0.04x |     -96.48% |
| ryml_yaml_tree_arena_reuse_reserve               |  313.30 |  29.25x | 2824.79% |          0.01 |       0.03x |     -96.58% |
| ryml_yaml_tree_arena_reuse                       |  312.34 |  29.16x | 2815.79% |          0.01 |       0.03x |     -96.57% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  315.47 |  29.45x | 2845.02% |          0.01 |       0.03x |     -96.60% |
| ryml_yaml_tree_arena_reuse_nofilter              |  303.99 |  28.38x | 2737.83% |          0.02 |       0.04x |     -96.48% |
| ryml_yaml_tree_arena_reserve                     |  308.63 |  28.81x | 2781.19% |          0.02 |       0.03x |     -96.53% |
| ryml_yaml_tree_arena                             |  305.38 |  28.51x | 2750.86% |          0.02 |       0.04x |     -96.49% |
| libyaml_arena                                    |   86.58 |   8.08x |  708.28% |          0.05 |       0.12x |     -87.63% |
| libyaml_arena_reuse                              |   87.45 |   8.16x |  716.40% |          0.05 |       0.12x |     -87.75% |
| libfyaml_arena                                   |   63.25 |   5.90x |  490.45% |          0.07 |       0.17x |     -83.06% |
| yamlcpp_arena                                    |   10.71 |   1.00x |    0.00% |          0.44 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

