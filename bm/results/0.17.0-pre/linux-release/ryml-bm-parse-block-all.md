## parse benchmark: block

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-block-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-block-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: block

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-block-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-block-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-block: MB/s](./ryml-bm-parse-block-all-mega_bytes_per_second.png)](./ryml-bm-parse-block-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-block: CPU time](./ryml-bm-parse-block-all-cpu_time_ms.png)](./ryml-bm-parse-block-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                    parse benchmark: block                                                   |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  273.10 |  27.29x | 2628.83% |        299.09 |       0.04x |     -96.34% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  181.77 |  18.16x | 1716.18% |        449.38 |       0.06x |     -94.49% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  269.07 |  26.89x | 2588.52% |        303.57 |       0.04x |     -96.28% |
| ryml_yaml_ievt_resize_inplace_reuse              |  270.83 |  27.06x | 2606.14% |        301.60 |       0.04x |     -96.30% |
| ryml_yaml_ievt_resize_inplace_reserve            |  273.47 |  27.32x | 2632.44% |        298.69 |       0.04x |     -96.34% |
| ryml_yaml_ievt_resize_inplace                    |  182.36 |  18.22x | 1722.10% |        447.93 |       0.05x |     -94.51% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  296.26 |  29.60x | 2860.20% |        275.71 |       0.03x |     -96.62% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  147.72 |  14.76x | 1375.97% |        552.97 |       0.07x |     -93.22% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  296.19 |  29.59x | 2859.46% |        275.78 |       0.03x |     -96.62% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  295.80 |  29.56x | 2855.56% |        276.14 |       0.03x |     -96.62% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  293.11 |  29.29x | 2828.68% |        278.68 |       0.03x |     -96.59% |
| ryml_yaml_ievt_noresize_inplace                  |  147.07 |  14.69x | 1369.50% |        555.40 |       0.07x |     -93.19% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  255.84 |  25.56x | 2456.35% |        319.27 |       0.04x |     -96.09% |
| ryml_yaml_tree_inplace_nofilter                  |  248.04 |  24.78x | 2378.35% |        329.32 |       0.04x |     -95.97% |
| ryml_yaml_tree_inplace_reuse_reserve             |  270.91 |  27.07x | 2606.94% |        301.51 |       0.04x |     -96.31% |
| ryml_yaml_tree_inplace_reuse                     |  271.06 |  27.08x | 2608.40% |        301.35 |       0.04x |     -96.31% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  269.74 |  26.95x | 2595.24% |        302.82 |       0.04x |     -96.29% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  270.91 |  27.07x | 2606.94% |        301.51 |       0.04x |     -96.31% |
| ryml_yaml_tree_inplace_reserve                   |  247.00 |  24.68x | 2368.00% |        330.70 |       0.04x |     -95.95% |
| ryml_yaml_tree_inplace                           |  245.04 |  24.48x | 2348.43% |        333.34 |       0.04x |     -95.92% |
| ryml_yaml_tree_arena_nofilter_reserve            |  222.37 |  22.22x | 2121.85% |        367.33 |       0.05x |     -95.50% |
| ryml_yaml_tree_arena_nofilter                    |  224.73 |  22.45x | 2145.49% |        363.47 |       0.04x |     -95.55% |
| ryml_yaml_tree_arena_reuse_reserve               |  263.23 |  26.30x | 2530.20% |        310.30 |       0.04x |     -96.20% |
| ryml_yaml_tree_arena_reuse                       |  264.39 |  26.42x | 2541.79% |        308.94 |       0.04x |     -96.21% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  263.85 |  26.36x | 2536.34% |        309.58 |       0.04x |     -96.21% |
| ryml_yaml_tree_arena_reuse_nofilter              |  234.41 |  23.42x | 2242.22% |        348.46 |       0.04x |     -95.73% |
| ryml_yaml_tree_arena_reserve                     |  227.93 |  22.77x | 2177.49% |        358.36 |       0.04x |     -95.61% |
| ryml_yaml_tree_arena                             |  233.37 |  23.32x | 2231.80% |        350.01 |       0.04x |     -95.71% |
| libyaml_arena                                    |   77.32 |   7.73x |  672.57% |       1056.42 |       0.13x |     -87.06% |
| libyaml_arena_reuse                              |   72.05 |   7.20x |  619.92% |       1133.69 |       0.14x |     -86.11% |
| libfyaml_arena                                   |   55.64 |   5.56x |  455.98% |       1467.96 |       0.18x |     -82.01% |
| yamlcpp_arena                                    |   10.01 |   1.00x |    0.00% |       8161.63 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

