## parse benchmark: trusty

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-trusty-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-trusty-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: trusty

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-trusty-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-trusty-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-trusty: MB/s](./ryml-bm-parse-trusty-all-mega_bytes_per_second.png)](./ryml-bm-parse-trusty-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-trusty: CPU time](./ryml-bm-parse-trusty-all-cpu_time_ms.png)](./ryml-bm-parse-trusty-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: trusty                                                   |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  248.77 |  25.09x | 2409.37% |          0.24 |       0.04x |     -96.01% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  131.39 |  13.25x | 1225.30% |          0.45 |       0.08x |     -92.45% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  248.07 |  25.02x | 2402.32% |          0.24 |       0.04x |     -96.00% |
| ryml_yaml_ievt_resize_inplace_reuse              |  249.10 |  25.13x | 2412.69% |          0.24 |       0.04x |     -96.02% |
| ryml_yaml_ievt_resize_inplace_reserve            |  245.90 |  24.80x | 2380.46% |          0.24 |       0.04x |     -95.97% |
| ryml_yaml_ievt_resize_inplace                    |  129.47 |  13.06x | 1206.01% |          0.46 |       0.08x |     -92.34% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  265.29 |  26.76x | 2576.03% |          0.22 |       0.04x |     -96.26% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   87.15 |   8.79x |  779.12% |          0.68 |       0.11x |     -88.62% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  260.75 |  26.30x | 2530.25% |          0.23 |       0.04x |     -96.20% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  263.95 |  26.63x | 2562.54% |          0.23 |       0.04x |     -96.24% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  259.52 |  26.18x | 2517.85% |          0.23 |       0.04x |     -96.18% |
| ryml_yaml_ievt_noresize_inplace                  |  131.52 |  13.27x | 1226.67% |          0.45 |       0.08x |     -92.46% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  239.02 |  24.11x | 2311.03% |          0.25 |       0.04x |     -95.85% |
| ryml_yaml_tree_inplace_nofilter                  |  223.11 |  22.51x | 2150.53% |          0.27 |       0.04x |     -95.56% |
| ryml_yaml_tree_inplace_reuse_reserve             |  238.45 |  24.05x | 2305.29% |          0.25 |       0.04x |     -95.84% |
| ryml_yaml_tree_inplace_reuse                     |  239.53 |  24.16x | 2316.18% |          0.25 |       0.04x |     -95.86% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  237.88 |  24.00x | 2299.57% |          0.25 |       0.04x |     -95.83% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  240.59 |  24.27x | 2326.83% |          0.25 |       0.04x |     -95.88% |
| ryml_yaml_tree_inplace_reserve                   |  239.97 |  24.21x | 2320.60% |          0.25 |       0.04x |     -95.87% |
| ryml_yaml_tree_inplace                           |  222.27 |  22.42x | 2142.10% |          0.27 |       0.04x |     -95.54% |
| ryml_yaml_tree_arena_nofilter_reserve            |  239.74 |  24.18x | 2318.26% |          0.25 |       0.04x |     -95.86% |
| ryml_yaml_tree_arena_nofilter                    |  221.77 |  22.37x | 2136.99% |          0.27 |       0.04x |     -95.53% |
| ryml_yaml_tree_arena_reuse_reserve               |  237.92 |  24.00x | 2299.90% |          0.25 |       0.04x |     -95.83% |
| ryml_yaml_tree_arena_reuse                       |  238.05 |  24.01x | 2301.28% |          0.25 |       0.04x |     -95.84% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  232.20 |  23.42x | 2242.25% |          0.26 |       0.04x |     -95.73% |
| ryml_yaml_tree_arena_reuse_nofilter              |  219.80 |  22.17x | 2117.14% |          0.27 |       0.05x |     -95.49% |
| ryml_yaml_tree_arena_reserve                     |  238.14 |  24.02x | 2302.14% |          0.25 |       0.04x |     -95.84% |
| ryml_yaml_tree_arena                             |  220.08 |  22.20x | 2119.98% |          0.27 |       0.05x |     -95.50% |
| libyaml_arena                                    |    0.00 |   0.00x | -100.00% |          0.00 |       0.00x |    -100.00% |
| libyaml_arena_reuse                              |    0.00 |   0.00x | -100.00% |          0.00 |       0.00x |    -100.00% |
| libfyaml_arena                                   |   35.56 |   3.59x |  258.75% |          1.67 |       0.28x |     -72.13% |
| yamlcpp_arena                                    |    9.91 |   1.00x |    0.00% |          6.00 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

