## parse benchmark: appveyor

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-appveyor-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-appveyor-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: appveyor

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-appveyor-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-appveyor-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-appveyor: MB/s](./ryml-bm-parse-appveyor-all-mega_bytes_per_second.png)](./ryml-bm-parse-appveyor-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-appveyor: CPU time](./ryml-bm-parse-appveyor-all-cpu_time_ms.png)](./ryml-bm-parse-appveyor-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: appveyor                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  275.04 |  26.18x | 2517.89% |          0.01 |       0.04x |     -96.18% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  141.99 |  13.51x | 1251.48% |          0.02 |       0.07x |     -92.60% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  274.28 |  26.11x | 2510.66% |          0.01 |       0.04x |     -96.17% |
| ryml_yaml_ievt_resize_inplace_reuse              |  265.38 |  25.26x | 2425.97% |          0.01 |       0.04x |     -96.04% |
| ryml_yaml_ievt_resize_inplace_reserve            |  264.34 |  25.16x | 2416.05% |          0.01 |       0.04x |     -96.03% |
| ryml_yaml_ievt_resize_inplace                    |  136.60 |  13.00x | 1200.19% |          0.02 |       0.08x |     -92.31% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  297.91 |  28.36x | 2735.58% |          0.01 |       0.04x |     -96.47% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   92.81 |   8.83x |  783.37% |          0.02 |       0.11x |     -88.68% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  296.74 |  28.24x | 2724.44% |          0.01 |       0.04x |     -96.46% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  284.08 |  27.04x | 2604.00% |          0.01 |       0.04x |     -96.30% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  281.04 |  26.75x | 2575.01% |          0.01 |       0.04x |     -96.26% |
| ryml_yaml_ievt_noresize_inplace                  |  135.35 |  12.88x | 1188.30% |          0.02 |       0.08x |     -92.24% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  276.22 |  26.29x | 2529.16% |          0.01 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace_nofilter                  |  261.00 |  24.84x | 2384.29% |          0.01 |       0.04x |     -95.97% |
| ryml_yaml_tree_inplace_reuse_reserve             |  266.04 |  25.32x | 2432.28% |          0.01 |       0.04x |     -96.05% |
| ryml_yaml_tree_inplace_reuse                     |  266.92 |  25.41x | 2440.67% |          0.01 |       0.04x |     -96.06% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  276.84 |  26.35x | 2535.06% |          0.01 |       0.04x |     -96.21% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  276.53 |  26.32x | 2532.16% |          0.01 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace_reserve                   |  261.35 |  24.88x | 2387.65% |          0.01 |       0.04x |     -95.98% |
| ryml_yaml_tree_inplace                           |  248.19 |  23.62x | 2262.34% |          0.01 |       0.04x |     -95.77% |
| ryml_yaml_tree_arena_nofilter_reserve            |  273.53 |  26.04x | 2503.59% |          0.01 |       0.04x |     -96.16% |
| ryml_yaml_tree_arena_nofilter                    |  258.76 |  24.63x | 2362.95% |          0.01 |       0.04x |     -95.94% |
| ryml_yaml_tree_arena_reuse_reserve               |  265.74 |  25.29x | 2429.38% |          0.01 |       0.04x |     -96.05% |
| ryml_yaml_tree_arena_reuse                       |  265.33 |  25.26x | 2425.53% |          0.01 |       0.04x |     -96.04% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  276.02 |  26.27x | 2527.25% |          0.01 |       0.04x |     -96.19% |
| ryml_yaml_tree_arena_reuse_nofilter              |  257.63 |  24.52x | 2352.25% |          0.01 |       0.04x |     -95.92% |
| ryml_yaml_tree_arena_reserve                     |  259.93 |  24.74x | 2374.15% |          0.01 |       0.04x |     -95.96% |
| ryml_yaml_tree_arena                             |  255.05 |  24.28x | 2327.64% |          0.01 |       0.04x |     -95.88% |
| libyaml_arena                                    |   78.16 |   7.44x |  643.93% |          0.03 |       0.13x |     -86.56% |
| libyaml_arena_reuse                              |   72.95 |   6.94x |  594.36% |          0.03 |       0.14x |     -85.60% |
| libfyaml_arena                                   |   48.29 |   4.60x |  359.60% |          0.04 |       0.22x |     -78.24% |
| yamlcpp_arena                                    |   10.51 |   1.00x |    0.00% |          0.20 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

