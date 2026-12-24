## parse benchmark: dq-crlf-pure

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-crlf-pure-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-crlf-pure-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-crlf-pure

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-crlf-pure-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-crlf-pure-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-crlf-pure: MB/s](./ryml-bm-parse-dq-crlf-pure-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-crlf-pure-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-crlf-pure: CPU time](./ryml-bm-parse-dq-crlf-pure-all-cpu_time_ms.png)](./ryml-bm-parse-dq-crlf-pure-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                parse benchmark: dq-crlf-pure                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  469.12 |  18.21x | 1721.41% |          2.63 |       0.05x |     -94.51% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  230.04 |   8.93x |  793.15% |          5.36 |       0.11x |     -88.80% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  468.59 |  18.19x | 1719.34% |          2.63 |       0.05x |     -94.50% |
| ryml_yaml_ievt_resize_inplace_reuse              |  200.91 |   7.80x |  680.05% |          6.14 |       0.13x |     -87.18% |
| ryml_yaml_ievt_resize_inplace_reserve            |  202.99 |   7.88x |  688.13% |          6.08 |       0.13x |     -87.31% |
| ryml_yaml_ievt_resize_inplace                    |  102.61 |   3.98x |  298.40% |         12.03 |       0.25x |     -74.90% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  448.97 |  17.43x | 1643.19% |          2.75 |       0.06x |     -94.26% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  157.05 |   6.10x |  509.77% |          7.86 |       0.16x |     -83.60% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  464.14 |  18.02x | 1702.06% |          2.66 |       0.06x |     -94.45% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  206.82 |   8.03x |  703.02% |          5.97 |       0.12x |     -87.55% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  209.66 |   8.14x |  714.01% |          5.89 |       0.12x |     -87.72% |
| ryml_yaml_ievt_noresize_inplace                  |  107.87 |   4.19x |  318.80% |         11.44 |       0.24x |     -76.12% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  467.36 |  18.15x | 1714.58% |          2.64 |       0.06x |     -94.49% |
| ryml_yaml_tree_inplace_nofilter                  |  470.68 |  18.27x | 1727.46% |          2.62 |       0.05x |     -94.53% |
| ryml_yaml_tree_inplace_reuse_reserve             |  219.94 |   8.54x |  753.96% |          5.61 |       0.12x |     -88.29% |
| ryml_yaml_tree_inplace_reuse                     |  218.10 |   8.47x |  746.81% |          5.66 |       0.12x |     -88.19% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  472.63 |  18.35x | 1735.06% |          2.61 |       0.05x |     -94.55% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  469.37 |  18.22x | 1722.37% |          2.63 |       0.05x |     -94.51% |
| ryml_yaml_tree_inplace_reserve                   |  208.42 |   8.09x |  709.22% |          5.92 |       0.12x |     -87.64% |
| ryml_yaml_tree_inplace                           |  216.71 |   8.41x |  741.39% |          5.69 |       0.12x |     -88.11% |
| ryml_yaml_tree_arena_nofilter_reserve            |  452.17 |  17.56x | 1655.60% |          2.73 |       0.06x |     -94.30% |
| ryml_yaml_tree_arena_nofilter                    |  455.97 |  17.70x | 1670.34% |          2.71 |       0.06x |     -94.35% |
| ryml_yaml_tree_arena_reuse_reserve               |  211.47 |   8.21x |  721.04% |          5.84 |       0.12x |     -87.82% |
| ryml_yaml_tree_arena_reuse                       |  213.65 |   8.30x |  729.53% |          5.78 |       0.12x |     -87.95% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  438.46 |  17.02x | 1602.38% |          2.81 |       0.06x |     -94.13% |
| ryml_yaml_tree_arena_reuse_nofilter              |  451.22 |  17.52x | 1651.93% |          2.73 |       0.06x |     -94.29% |
| ryml_yaml_tree_arena_reserve                     |  215.86 |   8.38x |  738.10% |          5.72 |       0.12x |     -88.07% |
| ryml_yaml_tree_arena                             |  215.73 |   8.38x |  737.59% |          5.72 |       0.12x |     -88.06% |
| libyaml_arena                                    |  184.99 |   7.18x |  618.24% |          6.67 |       0.14x |     -86.08% |
| libyaml_arena_reuse                              |  182.45 |   7.08x |  608.39% |          6.76 |       0.14x |     -85.88% |
| libfyaml_arena                                   |   69.48 |   2.70x |  169.78% |         17.76 |       0.37x |     -62.93% |
| yamlcpp_arena                                    |   25.76 |   1.00x |    0.00% |         47.92 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

