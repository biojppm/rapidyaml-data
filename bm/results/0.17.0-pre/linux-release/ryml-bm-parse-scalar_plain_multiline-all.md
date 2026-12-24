## parse benchmark: scalar_plain_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_plain_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_plain_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_plain_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_plain_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_plain_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_plain_multiline: MB/s](./ryml-bm-parse-scalar_plain_multiline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_plain_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_plain_multiline: CPU time](./ryml-bm-parse-scalar_plain_multiline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_plain_multiline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                           parse benchmark: scalar_plain_multiline                                           |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  418.26 |  27.87x | 2686.65% |          0.17 |       0.04x |     -96.41% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  210.47 |  14.02x | 1302.26% |          0.34 |       0.07x |     -92.87% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  419.00 |  27.92x | 2691.57% |          0.17 |       0.04x |     -96.42% |
| ryml_yaml_ievt_resize_inplace_reuse              |  248.29 |  16.54x | 1554.22% |          0.29 |       0.06x |     -93.95% |
| ryml_yaml_ievt_resize_inplace_reserve            |  247.58 |  16.49x | 1549.50% |          0.29 |       0.06x |     -93.94% |
| ryml_yaml_ievt_resize_inplace                    |  124.01 |   8.26x |  726.19% |          0.58 |       0.12x |     -87.90% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  422.24 |  28.13x | 2713.20% |          0.17 |       0.04x |     -96.45% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  140.51 |   9.36x |  836.13% |          0.51 |       0.11x |     -89.32% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  419.48 |  27.95x | 2694.77% |          0.17 |       0.04x |     -96.42% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  249.58 |  16.63x | 1562.85% |          0.29 |       0.06x |     -93.99% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  243.88 |  16.25x | 1524.84% |          0.30 |       0.06x |     -93.85% |
| ryml_yaml_ievt_noresize_inplace                  |  124.69 |   8.31x |  730.76% |          0.58 |       0.12x |     -87.96% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  418.49 |  27.88x | 2688.19% |          0.17 |       0.04x |     -96.41% |
| ryml_yaml_tree_inplace_nofilter                  |  418.01 |  27.85x | 2685.01% |          0.17 |       0.04x |     -96.41% |
| ryml_yaml_tree_inplace_reuse_reserve             |  233.67 |  15.57x | 1456.80% |          0.31 |       0.06x |     -93.58% |
| ryml_yaml_tree_inplace_reuse                     |  234.35 |  15.61x | 1461.35% |          0.31 |       0.06x |     -93.60% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  418.61 |  27.89x | 2688.97% |          0.17 |       0.04x |     -96.41% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  420.30 |  28.00x | 2700.26% |          0.17 |       0.04x |     -96.43% |
| ryml_yaml_tree_inplace_reserve                   |  234.07 |  15.60x | 1459.51% |          0.31 |       0.06x |     -93.59% |
| ryml_yaml_tree_inplace                           |  233.96 |  15.59x | 1458.76% |          0.31 |       0.06x |     -93.58% |
| ryml_yaml_tree_arena_nofilter_reserve            |  416.88 |  27.77x | 2677.44% |          0.17 |       0.04x |     -96.40% |
| ryml_yaml_tree_arena_nofilter                    |  415.54 |  27.69x | 2668.51% |          0.17 |       0.04x |     -96.39% |
| ryml_yaml_tree_arena_reuse_reserve               |  233.13 |  15.53x | 1453.21% |          0.31 |       0.06x |     -93.56% |
| ryml_yaml_tree_arena_reuse                       |  233.44 |  15.55x | 1455.33% |          0.31 |       0.06x |     -93.57% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  416.95 |  27.78x | 2677.93% |          0.17 |       0.04x |     -96.40% |
| ryml_yaml_tree_arena_reuse_nofilter              |  414.87 |  27.64x | 2664.05% |          0.17 |       0.04x |     -96.38% |
| ryml_yaml_tree_arena_reserve                     |  233.30 |  15.54x | 1454.38% |          0.31 |       0.06x |     -93.57% |
| ryml_yaml_tree_arena                             |  232.29 |  15.48x | 1447.62% |          0.31 |       0.06x |     -93.54% |
| libyaml_arena                                    |  138.04 |   9.20x |  819.69% |          0.52 |       0.11x |     -89.13% |
| libyaml_arena_reuse                              |  137.91 |   9.19x |  818.84% |          0.52 |       0.11x |     -89.12% |
| libfyaml_arena                                   |  175.64 |  11.70x | 1070.19% |          0.41 |       0.09x |     -91.45% |
| yamlcpp_arena                                    |   15.01 |   1.00x |    0.00% |          4.80 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

