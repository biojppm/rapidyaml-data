## parse benchmark: seq-url

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-url-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-url-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-url

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-url-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-url-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-url: MB/s](./ryml-bm-parse-seq-url-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-url-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-url: CPU time](./ryml-bm-parse-seq-url-all-cpu_time_ms.png)](./ryml-bm-parse-seq-url-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: seq-url                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  280.20 |  26.88x | 2587.94% |          2.78 |       0.04x |     -96.28% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  143.27 |  13.74x | 1274.45% |          5.44 |       0.07x |     -92.72% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  279.95 |  26.86x | 2585.56% |          2.79 |       0.04x |     -96.28% |
| ryml_yaml_ievt_resize_inplace_reuse              |  280.03 |  26.86x | 2586.38% |          2.78 |       0.04x |     -96.28% |
| ryml_yaml_ievt_resize_inplace_reserve            |  278.91 |  26.76x | 2575.59% |          2.80 |       0.04x |     -96.26% |
| ryml_yaml_ievt_resize_inplace                    |  137.18 |  13.16x | 1216.00% |          5.68 |       0.08x |     -92.40% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  275.60 |  26.44x | 2543.88% |          2.83 |       0.04x |     -96.22% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   95.53 |   9.16x |  816.46% |          8.16 |       0.11x |     -89.09% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  288.01 |  27.63x | 2662.90% |          2.71 |       0.04x |     -96.38% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  288.95 |  27.72x | 2671.87% |          2.70 |       0.04x |     -96.39% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  283.24 |  27.17x | 2617.15% |          2.75 |       0.04x |     -96.32% |
| ryml_yaml_ievt_noresize_inplace                  |  144.29 |  13.84x | 1284.22% |          5.40 |       0.07x |     -92.78% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  270.44 |  25.94x | 2494.33% |          2.88 |       0.04x |     -96.15% |
| ryml_yaml_tree_inplace_nofilter                  |  270.02 |  25.90x | 2490.29% |          2.89 |       0.04x |     -96.14% |
| ryml_yaml_tree_inplace_reuse_reserve             |  273.06 |  26.19x | 2519.48% |          2.86 |       0.04x |     -96.18% |
| ryml_yaml_tree_inplace_reuse                     |  272.87 |  26.18x | 2517.71% |          2.86 |       0.04x |     -96.18% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  272.79 |  26.17x | 2516.92% |          2.86 |       0.04x |     -96.18% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  272.38 |  26.13x | 2512.98% |          2.86 |       0.04x |     -96.17% |
| ryml_yaml_tree_inplace_reserve                   |  272.56 |  26.15x | 2514.70% |          2.86 |       0.04x |     -96.18% |
| ryml_yaml_tree_inplace                           |  270.79 |  25.98x | 2497.74% |          2.88 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_nofilter_reserve            |  265.71 |  25.49x | 2448.99% |          2.93 |       0.04x |     -96.08% |
| ryml_yaml_tree_arena_nofilter                    |  267.13 |  25.63x | 2462.62% |          2.92 |       0.04x |     -96.10% |
| ryml_yaml_tree_arena_reuse_reserve               |  267.73 |  25.68x | 2468.39% |          2.91 |       0.04x |     -96.11% |
| ryml_yaml_tree_arena_reuse                       |  267.43 |  25.65x | 2465.46% |          2.92 |       0.04x |     -96.10% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  266.74 |  25.59x | 2458.84% |          2.92 |       0.04x |     -96.09% |
| ryml_yaml_tree_arena_reuse_nofilter              |  267.58 |  25.67x | 2466.89% |          2.91 |       0.04x |     -96.10% |
| ryml_yaml_tree_arena_reserve                     |  266.94 |  25.61x | 2460.82% |          2.92 |       0.04x |     -96.10% |
| ryml_yaml_tree_arena                             |  267.06 |  25.62x | 2461.96% |          2.92 |       0.04x |     -96.10% |
| libyaml_arena                                    |   83.24 |   7.99x |  698.52% |          9.37 |       0.13x |     -87.48% |
| libyaml_arena_reuse                              |   86.26 |   8.27x |  727.48% |          9.04 |       0.12x |     -87.92% |
| libfyaml_arena                                   |   86.47 |   8.29x |  729.47% |          9.02 |       0.12x |     -87.94% |
| yamlcpp_arena                                    |   10.42 |   1.00x |    0.00% |         74.81 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

