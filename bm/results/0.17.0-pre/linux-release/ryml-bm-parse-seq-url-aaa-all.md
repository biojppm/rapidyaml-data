## parse benchmark: seq-url-aaa

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-url-aaa-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-url-aaa-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-url-aaa

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-url-aaa-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-url-aaa-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-url-aaa: MB/s](./ryml-bm-parse-seq-url-aaa-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-url-aaa-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-url-aaa: CPU time](./ryml-bm-parse-seq-url-aaa-all-cpu_time_ms.png)](./ryml-bm-parse-seq-url-aaa-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: seq-url-aaa                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  279.20 |  26.79x | 2579.08% |          2.79 |       0.04x |     -96.27% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  143.90 |  13.81x | 1280.81% |          5.42 |       0.07x |     -92.76% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  280.97 |  26.96x | 2596.13% |          2.78 |       0.04x |     -96.29% |
| ryml_yaml_ievt_resize_inplace_reuse              |  282.15 |  27.07x | 2607.41% |          2.76 |       0.04x |     -96.31% |
| ryml_yaml_ievt_resize_inplace_reserve            |  281.06 |  26.97x | 2596.98% |          2.78 |       0.04x |     -96.29% |
| ryml_yaml_ievt_resize_inplace                    |  144.51 |  13.87x | 1286.70% |          5.40 |       0.07x |     -92.79% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  290.67 |  27.89x | 2689.13% |          2.68 |       0.04x |     -96.41% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   96.24 |   9.23x |  823.45% |          8.11 |       0.11x |     -89.17% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  285.17 |  27.36x | 2636.44% |          2.74 |       0.04x |     -96.35% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  291.31 |  27.95x | 2695.34% |          2.68 |       0.04x |     -96.42% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  283.46 |  27.20x | 2619.98% |          2.75 |       0.04x |     -96.32% |
| ryml_yaml_ievt_noresize_inplace                  |  143.60 |  13.78x | 1277.90% |          5.43 |       0.07x |     -92.74% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  275.65 |  26.45x | 2545.04% |          2.83 |       0.04x |     -96.22% |
| ryml_yaml_tree_inplace_nofilter                  |  275.23 |  26.41x | 2541.02% |          2.83 |       0.04x |     -96.21% |
| ryml_yaml_tree_inplace_reuse_reserve             |  275.26 |  26.41x | 2541.33% |          2.83 |       0.04x |     -96.21% |
| ryml_yaml_tree_inplace_reuse                     |  274.07 |  26.30x | 2529.87% |          2.85 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  274.17 |  26.31x | 2530.83% |          2.84 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  269.39 |  25.85x | 2485.01% |          2.90 |       0.04x |     -96.13% |
| ryml_yaml_tree_inplace_reserve                   |  274.31 |  26.32x | 2532.21% |          2.84 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace                           |  274.57 |  26.35x | 2534.71% |          2.84 |       0.04x |     -96.20% |
| ryml_yaml_tree_arena_nofilter_reserve            |  270.42 |  25.95x | 2494.82% |          2.88 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_nofilter                    |  270.31 |  25.94x | 2493.77% |          2.89 |       0.04x |     -96.14% |
| ryml_yaml_tree_arena_reuse_reserve               |  269.95 |  25.90x | 2490.36% |          2.89 |       0.04x |     -96.14% |
| ryml_yaml_tree_arena_reuse                       |  270.63 |  25.97x | 2496.86% |          2.88 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  269.85 |  25.89x | 2489.43% |          2.89 |       0.04x |     -96.14% |
| ryml_yaml_tree_arena_reuse_nofilter              |  270.15 |  25.92x | 2492.25% |          2.89 |       0.04x |     -96.14% |
| ryml_yaml_tree_arena_reserve                     |  270.35 |  25.94x | 2494.20% |          2.89 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena                             |  270.62 |  25.97x | 2496.82% |          2.88 |       0.04x |     -96.15% |
| libyaml_arena                                    |   83.59 |   8.02x |  702.08% |          9.33 |       0.12x |     -87.53% |
| libyaml_arena_reuse                              |   86.46 |   8.30x |  729.65% |          9.02 |       0.12x |     -87.95% |
| libfyaml_arena                                   |   87.03 |   8.35x |  735.14% |          8.96 |       0.12x |     -88.03% |
| yamlcpp_arena                                    |   10.42 |   1.00x |    0.00% |         74.85 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

