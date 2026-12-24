## parse benchmark: syn-esc

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-syn-esc-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-syn-esc-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: syn-esc

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-syn-esc-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-syn-esc-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-esc: MB/s](./ryml-bm-parse-syn-esc-all-mega_bytes_per_second.png)](./ryml-bm-parse-syn-esc-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-esc: CPU time](./ryml-bm-parse-syn-esc-all-cpu_time_ms.png)](./ryml-bm-parse-syn-esc-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: syn-esc                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  453.97 |  37.23x | 3623.15% |          2.11 |       0.03x |     -97.31% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  228.73 |  18.76x | 1775.92% |          4.19 |       0.05x |     -94.67% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  450.28 |  36.93x | 3592.90% |          2.13 |       0.03x |     -97.29% |
| ryml_yaml_ievt_resize_inplace_reuse              |  226.39 |  18.57x | 1756.69% |          4.24 |       0.05x |     -94.61% |
| ryml_yaml_ievt_resize_inplace_reserve            |  218.17 |  17.89x | 1689.29% |          4.40 |       0.06x |     -94.41% |
| ryml_yaml_ievt_resize_inplace                    |  118.34 |   9.71x |  870.52% |          8.10 |       0.10x |     -89.70% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  489.82 |  40.17x | 3917.18% |          1.96 |       0.02x |     -97.51% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  165.02 |  13.53x | 1253.36% |          5.81 |       0.07x |     -92.61% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  491.05 |  40.27x | 3927.26% |          1.95 |       0.02x |     -97.52% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  230.58 |  18.91x | 1791.07% |          4.16 |       0.05x |     -94.71% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  230.05 |  18.87x | 1786.73% |          4.17 |       0.05x |     -94.70% |
| ryml_yaml_ievt_noresize_inplace                  |  114.39 |   9.38x |  838.18% |          8.38 |       0.11x |     -89.34% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  436.75 |  35.82x | 3481.94% |          2.20 |       0.03x |     -97.21% |
| ryml_yaml_tree_inplace_nofilter                  |  431.26 |  35.37x | 3436.88% |          2.22 |       0.03x |     -97.17% |
| ryml_yaml_tree_inplace_reuse_reserve             |  229.69 |  18.84x | 1783.74% |          4.17 |       0.05x |     -94.69% |
| ryml_yaml_tree_inplace_reuse                     |  228.89 |  18.77x | 1777.19% |          4.19 |       0.05x |     -94.67% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  437.62 |  35.89x | 3489.09% |          2.19 |       0.03x |     -97.21% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  438.93 |  36.00x | 3499.80% |          2.18 |       0.03x |     -97.22% |
| ryml_yaml_tree_inplace_reserve                   |  230.74 |  18.92x | 1792.38% |          4.16 |       0.05x |     -94.72% |
| ryml_yaml_tree_inplace                           |  230.42 |  18.90x | 1789.75% |          4.16 |       0.05x |     -94.71% |
| ryml_yaml_tree_arena_nofilter_reserve            |  423.39 |  34.72x | 3372.33% |          2.26 |       0.03x |     -97.12% |
| ryml_yaml_tree_arena_nofilter                    |  424.75 |  34.84x | 3383.55% |          2.26 |       0.03x |     -97.13% |
| ryml_yaml_tree_arena_reuse_reserve               |  227.27 |  18.64x | 1763.90% |          4.22 |       0.05x |     -94.63% |
| ryml_yaml_tree_arena_reuse                       |  227.09 |  18.62x | 1762.44% |          4.22 |       0.05x |     -94.63% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  425.98 |  34.94x | 3393.61% |          2.25 |       0.03x |     -97.14% |
| ryml_yaml_tree_arena_reuse_nofilter              |  424.56 |  34.82x | 3381.94% |          2.26 |       0.03x |     -97.13% |
| ryml_yaml_tree_arena_reserve                     |  226.58 |  18.58x | 1758.23% |          4.23 |       0.05x |     -94.62% |
| ryml_yaml_tree_arena                             |  227.26 |  18.64x | 1763.85% |          4.22 |       0.05x |     -94.63% |
| libyaml_arena                                    |   80.97 |   6.64x |  564.04% |         11.84 |       0.15x |     -84.94% |
| libyaml_arena_reuse                              |   83.50 |   6.85x |  584.82% |         11.48 |       0.15x |     -85.40% |
| libfyaml_arena                                   |    0.12 |   0.01x |  -99.03% |       8110.40 |     103.13x |   10213.08% |
| yamlcpp_arena                                    |   12.19 |   1.00x |    0.00% |         78.64 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

