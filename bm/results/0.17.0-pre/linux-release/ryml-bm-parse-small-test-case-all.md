## parse benchmark: small-test-case

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-small-test-case-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-small-test-case-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: small-test-case

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-small-test-case-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-small-test-case-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-small-test-case: MB/s](./ryml-bm-parse-small-test-case-all-mega_bytes_per_second.png)](./ryml-bm-parse-small-test-case-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-small-test-case: CPU time](./ryml-bm-parse-small-test-case-all-cpu_time_ms.png)](./ryml-bm-parse-small-test-case-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                               parse benchmark: small-test-case                                              |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  474.46 |  31.52x | 3052.07% |          0.61 |       0.03x |     -96.83% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  256.00 |  17.01x | 1600.72% |          1.13 |       0.06x |     -94.12% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  477.39 |  31.72x | 3071.51% |          0.61 |       0.03x |     -96.85% |
| ryml_yaml_ievt_resize_inplace_reuse              |  286.65 |  19.04x | 1804.36% |          1.01 |       0.05x |     -94.75% |
| ryml_yaml_ievt_resize_inplace_reserve            |  289.18 |  19.21x | 1821.15% |          1.00 |       0.05x |     -94.79% |
| ryml_yaml_ievt_resize_inplace                    |  150.24 |   9.98x |  898.12% |          1.92 |       0.10x |     -89.98% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  487.66 |  32.40x | 3139.74% |          0.59 |       0.03x |     -96.91% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  164.67 |  10.94x |  994.00% |          1.76 |       0.09x |     -90.86% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  487.74 |  32.40x | 3140.30% |          0.59 |       0.03x |     -96.91% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  278.77 |  18.52x | 1752.00% |          1.04 |       0.05x |     -94.60% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  286.82 |  19.05x | 1805.46% |          1.01 |       0.05x |     -94.75% |
| ryml_yaml_ievt_noresize_inplace                  |  145.43 |   9.66x |  866.13% |          1.99 |       0.10x |     -89.65% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  463.26 |  30.78x | 2977.66% |          0.62 |       0.03x |     -96.75% |
| ryml_yaml_tree_inplace_nofilter                  |  461.96 |  30.69x | 2969.03% |          0.63 |       0.03x |     -96.74% |
| ryml_yaml_tree_inplace_reuse_reserve             |  284.80 |  18.92x | 1792.03% |          1.02 |       0.05x |     -94.71% |
| ryml_yaml_tree_inplace_reuse                     |  288.71 |  19.18x | 1818.00% |          1.00 |       0.05x |     -94.79% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  465.50 |  30.93x | 2992.53% |          0.62 |       0.03x |     -96.77% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  465.57 |  30.93x | 2992.97% |          0.62 |       0.03x |     -96.77% |
| ryml_yaml_tree_inplace_reserve                   |  286.30 |  19.02x | 1802.05% |          1.01 |       0.05x |     -94.74% |
| ryml_yaml_tree_inplace                           |  286.55 |  19.04x | 1803.68% |          1.01 |       0.05x |     -94.75% |
| ryml_yaml_tree_arena_nofilter_reserve            |  454.70 |  30.21x | 2920.77% |          0.64 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_nofilter                    |  454.99 |  30.23x | 2922.72% |          0.64 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_reuse_reserve               |  283.97 |  18.87x | 1786.53% |          1.02 |       0.05x |     -94.70% |
| ryml_yaml_tree_arena_reuse                       |  284.44 |  18.90x | 1789.64% |          1.02 |       0.05x |     -94.71% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  453.50 |  30.13x | 2912.77% |          0.64 |       0.03x |     -96.68% |
| ryml_yaml_tree_arena_reuse_nofilter              |  451.05 |  29.97x | 2896.53% |          0.64 |       0.03x |     -96.66% |
| ryml_yaml_tree_arena_reserve                     |  283.08 |  18.81x | 1780.61% |          1.02 |       0.05x |     -94.68% |
| ryml_yaml_tree_arena                             |  282.26 |  18.75x | 1775.15% |          1.02 |       0.05x |     -94.67% |
| libyaml_arena                                    |   77.55 |   5.15x |  415.22% |          3.73 |       0.19x |     -80.59% |
| libyaml_arena_reuse                              |   78.21 |   5.20x |  419.61% |          3.70 |       0.19x |     -80.75% |
| libfyaml_arena                                   |   48.37 |   3.21x |  221.35% |          5.98 |       0.31x |     -68.88% |
| yamlcpp_arena                                    |   15.05 |   1.00x |    0.00% |         19.21 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

