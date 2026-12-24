## parse benchmark: travis

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-travis-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-travis-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: travis

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-travis-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-travis-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-travis: MB/s](./ryml-bm-parse-travis-all-mega_bytes_per_second.png)](./ryml-bm-parse-travis-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-travis: CPU time](./ryml-bm-parse-travis-all-cpu_time_ms.png)](./ryml-bm-parse-travis-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: travis                                                   |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  325.13 |  27.95x | 2695.00% |          0.01 |       0.04x |     -96.42% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  167.22 |  14.38x | 1337.53% |          0.02 |       0.07x |     -93.04% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  325.32 |  27.97x | 2696.67% |          0.01 |       0.04x |     -96.42% |
| ryml_yaml_ievt_resize_inplace_reuse              |  297.73 |  25.60x | 2459.51% |          0.01 |       0.04x |     -96.09% |
| ryml_yaml_ievt_resize_inplace_reserve            |  297.94 |  25.61x | 2461.32% |          0.01 |       0.04x |     -96.10% |
| ryml_yaml_ievt_resize_inplace                    |  151.71 |  13.04x | 1204.17% |          0.03 |       0.08x |     -92.33% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  324.89 |  27.93x | 2692.98% |          0.01 |       0.04x |     -96.42% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  106.28 |   9.14x |  813.65% |          0.04 |       0.11x |     -89.05% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  323.52 |  27.81x | 2681.21% |          0.01 |       0.04x |     -96.40% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  295.19 |  25.38x | 2437.67% |          0.01 |       0.04x |     -96.06% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  295.01 |  25.36x | 2436.06% |          0.01 |       0.04x |     -96.06% |
| ryml_yaml_ievt_noresize_inplace                  |  145.16 |  12.48x | 1147.87% |          0.03 |       0.08x |     -91.99% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  316.95 |  27.25x | 2624.74% |          0.01 |       0.04x |     -96.33% |
| ryml_yaml_tree_inplace_nofilter                  |  304.77 |  26.20x | 2519.99% |          0.01 |       0.04x |     -96.18% |
| ryml_yaml_tree_inplace_reuse_reserve             |  291.79 |  25.08x | 2408.42% |          0.01 |       0.04x |     -96.01% |
| ryml_yaml_tree_inplace_reuse                     |  291.77 |  25.08x | 2408.29% |          0.01 |       0.04x |     -96.01% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  318.50 |  27.38x | 2638.06% |          0.01 |       0.04x |     -96.35% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  318.31 |  27.36x | 2636.40% |          0.01 |       0.04x |     -96.35% |
| ryml_yaml_tree_inplace_reserve                   |  290.43 |  24.97x | 2396.71% |          0.01 |       0.04x |     -95.99% |
| ryml_yaml_tree_inplace                           |  279.16 |  24.00x | 2299.86% |          0.01 |       0.04x |     -95.83% |
| ryml_yaml_tree_arena_nofilter_reserve            |  316.49 |  27.21x | 2620.73% |          0.01 |       0.04x |     -96.32% |
| ryml_yaml_tree_arena_nofilter                    |  303.41 |  26.08x | 2508.35% |          0.01 |       0.04x |     -96.17% |
| ryml_yaml_tree_arena_reuse_reserve               |  290.73 |  24.99x | 2399.32% |          0.01 |       0.04x |     -96.00% |
| ryml_yaml_tree_arena_reuse                       |  291.15 |  25.03x | 2402.88% |          0.01 |       0.04x |     -96.00% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  317.57 |  27.30x | 2630.01% |          0.01 |       0.04x |     -96.34% |
| ryml_yaml_tree_arena_reuse_nofilter              |  302.69 |  26.02x | 2502.17% |          0.01 |       0.04x |     -96.16% |
| ryml_yaml_tree_arena_reserve                     |  287.10 |  24.68x | 2368.09% |          0.01 |       0.04x |     -95.95% |
| ryml_yaml_tree_arena                             |  281.81 |  24.23x | 2322.65% |          0.01 |       0.04x |     -95.87% |
| libyaml_arena                                    |   86.61 |   7.45x |  644.58% |          0.05 |       0.13x |     -86.57% |
| libyaml_arena_reuse                              |   86.63 |   7.45x |  644.77% |          0.05 |       0.13x |     -86.57% |
| libfyaml_arena                                   |   62.32 |   5.36x |  435.74% |          0.07 |       0.19x |     -81.33% |
| yamlcpp_arena                                    |   11.63 |   1.00x |    0.00% |          0.35 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

