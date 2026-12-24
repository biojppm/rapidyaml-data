## parse benchmark: short

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-short-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-short-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: short

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-short-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-short-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-short: MB/s](./ryml-bm-parse-short-all-mega_bytes_per_second.png)](./ryml-bm-parse-short-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-short: CPU time](./ryml-bm-parse-short-all-cpu_time_ms.png)](./ryml-bm-parse-short-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                    parse benchmark: short                                                   |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  146.65 |  25.92x | 2492.42% |          2.17 |       0.04x |     -96.14% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   77.48 |  13.70x | 1269.71% |          4.11 |       0.07x |     -92.70% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  145.75 |  25.77x | 2476.54% |          2.19 |       0.04x |     -96.12% |
| ryml_yaml_ievt_resize_inplace_reuse              |  150.98 |  26.69x | 2569.03% |          2.11 |       0.04x |     -96.25% |
| ryml_yaml_ievt_resize_inplace_reserve            |  151.77 |  26.83x | 2583.00% |          2.10 |       0.04x |     -96.27% |
| ryml_yaml_ievt_resize_inplace                    |   80.98 |  14.32x | 1331.65% |          3.93 |       0.07x |     -93.02% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  163.92 |  28.98x | 2797.71% |          1.94 |       0.03x |     -96.55% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   54.94 |   9.71x |  871.29% |          5.80 |       0.10x |     -89.70% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  157.97 |  27.93x | 2692.70% |          2.02 |       0.04x |     -96.42% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  163.91 |  28.98x | 2797.65% |          1.94 |       0.03x |     -96.55% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  161.77 |  28.60x | 2759.74% |          1.97 |       0.03x |     -96.50% |
| ryml_yaml_ievt_noresize_inplace                  |   82.83 |  14.64x | 1364.21% |          3.85 |       0.07x |     -93.17% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  147.02 |  25.99x | 2499.03% |          2.17 |       0.04x |     -96.15% |
| ryml_yaml_tree_inplace_nofilter                  |  145.89 |  25.79x | 2479.12% |          2.18 |       0.04x |     -96.12% |
| ryml_yaml_tree_inplace_reuse_reserve             |  144.61 |  25.56x | 2456.48% |          2.20 |       0.04x |     -96.09% |
| ryml_yaml_tree_inplace_reuse                     |  146.00 |  25.81x | 2480.96% |          2.18 |       0.04x |     -96.13% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  147.23 |  26.03x | 2502.67% |          2.16 |       0.04x |     -96.16% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  147.19 |  26.02x | 2502.05% |          2.16 |       0.04x |     -96.16% |
| ryml_yaml_tree_inplace_reserve                   |  145.90 |  25.79x | 2479.16% |          2.18 |       0.04x |     -96.12% |
| ryml_yaml_tree_inplace                           |  147.36 |  26.05x | 2504.99% |          2.16 |       0.04x |     -96.16% |
| ryml_yaml_tree_arena_nofilter_reserve            |  145.69 |  25.75x | 2475.46% |          2.19 |       0.04x |     -96.12% |
| ryml_yaml_tree_arena_nofilter                    |  145.86 |  25.79x | 2478.59% |          2.18 |       0.04x |     -96.12% |
| ryml_yaml_tree_arena_reuse_reserve               |  145.97 |  25.80x | 2480.41% |          2.18 |       0.04x |     -96.12% |
| ryml_yaml_tree_arena_reuse                       |  145.35 |  25.69x | 2469.48% |          2.19 |       0.04x |     -96.11% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  145.61 |  25.74x | 2474.11% |          2.19 |       0.04x |     -96.12% |
| ryml_yaml_tree_arena_reuse_nofilter              |  143.85 |  25.43x | 2442.98% |          2.21 |       0.04x |     -96.07% |
| ryml_yaml_tree_arena_reserve                     |  145.29 |  25.68x | 2468.48% |          2.19 |       0.04x |     -96.11% |
| ryml_yaml_tree_arena                             |  145.32 |  25.69x | 2468.93% |          2.19 |       0.04x |     -96.11% |
| libyaml_arena                                    |   47.89 |   8.47x |  746.64% |          6.65 |       0.12x |     -88.19% |
| libyaml_arena_reuse                              |   50.64 |   8.95x |  795.29% |          6.29 |       0.11x |     -88.83% |
| libfyaml_arena                                   |    0.04 |   0.01x |  -99.30% |       8034.40 |     142.70x |   14170.41% |
| yamlcpp_arena                                    |    5.66 |   1.00x |    0.00% |         56.30 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

