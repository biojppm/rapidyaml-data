## parse benchmark: dq-dense8k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-dense8k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-dense8k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-dense8k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-dense8k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-dense8k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-dense8k: MB/s](./ryml-bm-parse-dq-dense8k-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-dense8k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-dense8k: CPU time](./ryml-bm-parse-dq-dense8k-all-cpu_time_ms.png)](./ryml-bm-parse-dq-dense8k-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: dq-dense8k                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  509.36 |  19.19x | 1818.57% |          2.57 |       0.05x |     -94.79% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  253.45 |   9.55x |  854.64% |          5.17 |       0.10x |     -89.52% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  509.44 |  19.19x | 1818.88% |          2.57 |       0.05x |     -94.79% |
| ryml_yaml_ievt_resize_inplace_reuse              |  213.40 |   8.04x |  703.81% |          6.14 |       0.12x |     -87.56% |
| ryml_yaml_ievt_resize_inplace_reserve            |  213.87 |   8.06x |  705.56% |          6.13 |       0.12x |     -87.59% |
| ryml_yaml_ievt_resize_inplace                    |  107.98 |   4.07x |  306.73% |         12.14 |       0.25x |     -75.41% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  505.00 |  19.02x | 1802.15% |          2.60 |       0.05x |     -94.74% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  168.73 |   6.36x |  535.55% |          7.77 |       0.16x |     -84.27% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  507.66 |  19.12x | 1812.17% |          2.58 |       0.05x |     -94.77% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  221.54 |   8.34x |  734.45% |          5.92 |       0.12x |     -88.02% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  221.59 |   8.35x |  734.64% |          5.92 |       0.12x |     -88.02% |
| ryml_yaml_ievt_noresize_inplace                  |  110.12 |   4.15x |  314.77% |         11.91 |       0.24x |     -75.89% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  501.91 |  18.91x | 1790.53% |          2.61 |       0.05x |     -94.71% |
| ryml_yaml_tree_inplace_nofilter                  |  503.16 |  18.95x | 1795.22% |          2.61 |       0.05x |     -94.72% |
| ryml_yaml_tree_inplace_reuse_reserve             |  220.21 |   8.29x |  729.45% |          5.96 |       0.12x |     -87.94% |
| ryml_yaml_tree_inplace_reuse                     |  220.49 |   8.30x |  730.49% |          5.95 |       0.12x |     -87.96% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  504.44 |  19.00x | 1800.04% |          2.60 |       0.05x |     -94.74% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  504.92 |  19.02x | 1801.85% |          2.60 |       0.05x |     -94.74% |
| ryml_yaml_tree_inplace_reserve                   |  220.16 |   8.29x |  729.25% |          5.96 |       0.12x |     -87.94% |
| ryml_yaml_tree_inplace                           |  219.04 |   8.25x |  725.03% |          5.99 |       0.12x |     -87.88% |
| ryml_yaml_tree_arena_nofilter_reserve            |  485.26 |  18.28x | 1727.79% |          2.70 |       0.05x |     -94.53% |
| ryml_yaml_tree_arena_nofilter                    |  485.63 |  18.29x | 1729.20% |          2.70 |       0.05x |     -94.53% |
| ryml_yaml_tree_arena_reuse_reserve               |  216.63 |   8.16x |  715.95% |          6.05 |       0.12x |     -87.74% |
| ryml_yaml_tree_arena_reuse                       |  213.38 |   8.04x |  703.71% |          6.15 |       0.12x |     -87.56% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  472.95 |  17.81x | 1681.44% |          2.77 |       0.06x |     -94.39% |
| ryml_yaml_tree_arena_reuse_nofilter              |  484.42 |  18.25x | 1724.63% |          2.71 |       0.05x |     -94.52% |
| ryml_yaml_tree_arena_reserve                     |  212.83 |   8.02x |  701.67% |          6.16 |       0.12x |     -87.53% |
| ryml_yaml_tree_arena                             |  212.94 |   8.02x |  702.08% |          6.16 |       0.12x |     -87.53% |
| libyaml_arena                                    |  187.91 |   7.08x |  607.80% |          6.98 |       0.14x |     -85.87% |
| libyaml_arena_reuse                              |  190.46 |   7.17x |  617.38% |          6.89 |       0.14x |     -86.06% |
| libfyaml_arena                                   |   99.90 |   3.76x |  276.30% |         13.13 |       0.27x |     -73.43% |
| yamlcpp_arena                                    |   26.55 |   1.00x |    0.00% |         49.39 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

