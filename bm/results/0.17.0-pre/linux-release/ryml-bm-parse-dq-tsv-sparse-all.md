## parse benchmark: dq-tsv-sparse

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-tsv-sparse-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-tsv-sparse-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-tsv-sparse

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-tsv-sparse-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-tsv-sparse-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-tsv-sparse: MB/s](./ryml-bm-parse-dq-tsv-sparse-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-tsv-sparse-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-tsv-sparse: CPU time](./ryml-bm-parse-dq-tsv-sparse-all-cpu_time_ms.png)](./ryml-bm-parse-dq-tsv-sparse-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                parse benchmark: dq-tsv-sparse                                               |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  478.88 |  17.58x | 1657.77% |          4.58 |       0.06x |     -94.31% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  243.45 |   8.94x |  793.59% |          9.02 |       0.11x |     -88.81% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  482.53 |  17.71x | 1671.15% |          4.55 |       0.06x |     -94.35% |
| ryml_yaml_ievt_resize_inplace_reuse              |  198.16 |   7.27x |  627.36% |         11.08 |       0.14x |     -86.25% |
| ryml_yaml_ievt_resize_inplace_reserve            |  198.83 |   7.30x |  629.83% |         11.04 |       0.14x |     -86.30% |
| ryml_yaml_ievt_resize_inplace                    |  101.15 |   3.71x |  271.28% |         21.70 |       0.27x |     -73.07% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  484.28 |  17.78x | 1677.58% |          4.53 |       0.06x |     -94.37% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  162.55 |   5.97x |  496.64% |         13.50 |       0.17x |     -83.24% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  484.66 |  17.79x | 1678.97% |          4.53 |       0.06x |     -94.38% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  201.62 |   7.40x |  640.08% |         10.89 |       0.14x |     -86.49% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  202.18 |   7.42x |  642.11% |         10.86 |       0.13x |     -86.52% |
| ryml_yaml_ievt_noresize_inplace                  |  101.08 |   3.71x |  271.04% |         21.71 |       0.27x |     -73.05% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  482.08 |  17.69x | 1669.49% |          4.55 |       0.06x |     -94.35% |
| ryml_yaml_tree_inplace_nofilter                  |  481.03 |  17.66x | 1665.66% |          4.56 |       0.06x |     -94.34% |
| ryml_yaml_tree_inplace_reuse_reserve             |  198.62 |   7.29x |  629.04% |         11.05 |       0.14x |     -86.28% |
| ryml_yaml_tree_inplace_reuse                     |  196.56 |   7.21x |  621.47% |         11.17 |       0.14x |     -86.14% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  469.22 |  17.22x | 1622.29% |          4.68 |       0.06x |     -94.19% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  477.48 |  17.53x | 1652.61% |          4.60 |       0.06x |     -94.29% |
| ryml_yaml_tree_inplace_reserve                   |  198.99 |   7.30x |  630.39% |         11.03 |       0.14x |     -86.31% |
| ryml_yaml_tree_inplace                           |  198.98 |   7.30x |  630.37% |         11.03 |       0.14x |     -86.31% |
| ryml_yaml_tree_arena_nofilter_reserve            |  465.96 |  17.10x | 1610.32% |          4.71 |       0.06x |     -94.15% |
| ryml_yaml_tree_arena_nofilter                    |  466.45 |  17.12x | 1612.15% |          4.71 |       0.06x |     -94.16% |
| ryml_yaml_tree_arena_reuse_reserve               |  196.75 |   7.22x |  622.18% |         11.16 |       0.14x |     -86.15% |
| ryml_yaml_tree_arena_reuse                       |  195.26 |   7.17x |  616.72% |         11.24 |       0.14x |     -86.05% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  465.96 |  17.10x | 1610.32% |          4.71 |       0.06x |     -94.15% |
| ryml_yaml_tree_arena_reuse_nofilter              |  464.05 |  17.03x | 1603.32% |          4.73 |       0.06x |     -94.13% |
| ryml_yaml_tree_arena_reserve                     |  198.00 |   7.27x |  626.78% |         11.09 |       0.14x |     -86.24% |
| ryml_yaml_tree_arena                             |  199.11 |   7.31x |  630.85% |         11.02 |       0.14x |     -86.32% |
| libyaml_arena                                    |  170.16 |   6.25x |  524.57% |         12.90 |       0.16x |     -83.99% |
| libyaml_arena_reuse                              |  171.55 |   6.30x |  529.67% |         12.79 |       0.16x |     -84.12% |
| libfyaml_arena                                   |   24.95 |   0.92x |   -8.42% |         87.97 |       1.09x |       9.19% |
| yamlcpp_arena                                    |   27.24 |   1.00x |    0.00% |         80.56 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

