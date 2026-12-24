## parse benchmark: style_seqs_flow_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_flow_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner10: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner10: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner10-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                      parse benchmark: style_seqs_flow_outer1000_inner10                                     |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  123.55 |  32.39x | 3139.07% |          0.35 |       0.03x |     -96.91% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   68.19 |  17.88x | 1687.76% |          0.63 |       0.06x |     -94.41% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  122.71 |  32.17x | 3117.21% |          0.35 |       0.03x |     -96.89% |
| ryml_yaml_ievt_resize_inplace_reuse              |  123.41 |  32.36x | 3135.54% |          0.35 |       0.03x |     -96.91% |
| ryml_yaml_ievt_resize_inplace_reserve            |  123.65 |  32.42x | 3141.82% |          0.35 |       0.03x |     -96.92% |
| ryml_yaml_ievt_resize_inplace                    |   67.82 |  17.78x | 1677.98% |          0.63 |       0.06x |     -94.38% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  136.50 |  35.79x | 3478.66% |          0.31 |       0.03x |     -97.21% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   46.25 |  12.13x | 1112.63% |          0.93 |       0.08x |     -91.75% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  137.84 |  36.14x | 3513.70% |          0.31 |       0.03x |     -97.23% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  136.65 |  35.83x | 3482.65% |          0.31 |       0.03x |     -97.21% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  136.03 |  35.66x | 3466.46% |          0.32 |       0.03x |     -97.20% |
| ryml_yaml_ievt_noresize_inplace                  |   69.71 |  18.28x | 1727.70% |          0.62 |       0.05x |     -94.53% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  110.16 |  28.88x | 2788.05% |          0.39 |       0.03x |     -96.54% |
| ryml_yaml_tree_inplace_nofilter                  |   80.88 |  21.20x | 2020.50% |          0.53 |       0.05x |     -95.28% |
| ryml_yaml_tree_inplace_reuse_reserve             |  109.88 |  28.81x | 2780.76% |          0.39 |       0.03x |     -96.53% |
| ryml_yaml_tree_inplace_reuse                     |  110.10 |  28.86x | 2786.46% |          0.39 |       0.03x |     -96.54% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  109.74 |  28.77x | 2777.11% |          0.39 |       0.03x |     -96.52% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  109.33 |  28.66x | 2766.29% |          0.39 |       0.03x |     -96.51% |
| ryml_yaml_tree_inplace_reserve                   |  108.88 |  28.54x | 2754.45% |          0.39 |       0.04x |     -96.50% |
| ryml_yaml_tree_inplace                           |   81.07 |  21.26x | 2025.53% |          0.53 |       0.05x |     -95.30% |
| ryml_yaml_tree_arena_nofilter_reserve            |  109.29 |  28.65x | 2765.38% |          0.39 |       0.03x |     -96.51% |
| ryml_yaml_tree_arena_nofilter                    |   78.93 |  20.69x | 1969.27% |          0.54 |       0.05x |     -95.17% |
| ryml_yaml_tree_arena_reuse_reserve               |  102.98 |  27.00x | 2599.83% |          0.42 |       0.04x |     -96.30% |
| ryml_yaml_tree_arena_reuse                       |  106.90 |  28.03x | 2702.59% |          0.40 |       0.04x |     -96.43% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  104.23 |  27.33x | 2632.70% |          0.41 |       0.04x |     -96.34% |
| ryml_yaml_tree_arena_reuse_nofilter              |   79.60 |  20.87x | 1987.01% |          0.54 |       0.05x |     -95.21% |
| ryml_yaml_tree_arena_reserve                     |  104.42 |  27.38x | 2637.55% |          0.41 |       0.04x |     -96.35% |
| ryml_yaml_tree_arena                             |   80.36 |  21.07x | 2006.78% |          0.53 |       0.05x |     -95.25% |
| libyaml_arena                                    |   27.49 |   7.21x |  620.71% |          1.56 |       0.14x |     -86.12% |
| libyaml_arena_reuse                              |   30.20 |   7.92x |  691.78% |          1.42 |       0.13x |     -87.37% |
| libfyaml_arena                                   |   15.93 |   4.18x |  317.67% |          2.69 |       0.24x |     -76.06% |
| yamlcpp_arena                                    |    3.81 |   1.00x |    0.00% |         11.25 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

