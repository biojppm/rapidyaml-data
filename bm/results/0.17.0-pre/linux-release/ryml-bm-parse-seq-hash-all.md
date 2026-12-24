## parse benchmark: seq-hash

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-hash-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-hash-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-hash

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-hash-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-hash-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-hash: MB/s](./ryml-bm-parse-seq-hash-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-hash-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-hash: CPU time](./ryml-bm-parse-seq-hash-all-cpu_time_ms.png)](./ryml-bm-parse-seq-hash-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: seq-hash                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  308.54 |  26.81x | 2581.37% |          3.55 |       0.04x |     -96.27% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  156.11 |  13.57x | 1256.66% |          7.02 |       0.07x |     -92.63% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  309.59 |  26.90x | 2590.49% |          3.54 |       0.04x |     -96.28% |
| ryml_yaml_ievt_resize_inplace_reuse              |  312.43 |  27.15x | 2615.17% |          3.51 |       0.04x |     -96.32% |
| ryml_yaml_ievt_resize_inplace_reserve            |  312.71 |  27.18x | 2617.61% |          3.51 |       0.04x |     -96.32% |
| ryml_yaml_ievt_resize_inplace                    |  155.68 |  13.53x | 1252.98% |          7.04 |       0.07x |     -92.61% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  322.76 |  28.05x | 2704.93% |          3.40 |       0.04x |     -96.43% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  108.22 |   9.40x |  840.49% |         10.13 |       0.11x |     -89.37% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  324.68 |  28.22x | 2721.60% |          3.38 |       0.04x |     -96.46% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  322.21 |  28.00x | 2700.18% |          3.40 |       0.04x |     -96.43% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  323.06 |  28.08x | 2707.59% |          3.39 |       0.04x |     -96.44% |
| ryml_yaml_ievt_noresize_inplace                  |  161.43 |  14.03x | 1302.94% |          6.79 |       0.07x |     -92.87% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  306.41 |  26.63x | 2562.85% |          3.58 |       0.04x |     -96.24% |
| ryml_yaml_tree_inplace_nofilter                  |  306.12 |  26.60x | 2560.32% |          3.58 |       0.04x |     -96.24% |
| ryml_yaml_tree_inplace_reuse_reserve             |  306.20 |  26.61x | 2561.02% |          3.58 |       0.04x |     -96.24% |
| ryml_yaml_tree_inplace_reuse                     |  305.45 |  26.54x | 2554.47% |          3.59 |       0.04x |     -96.23% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  306.99 |  26.68x | 2567.85% |          3.57 |       0.04x |     -96.25% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  304.52 |  26.46x | 2546.41% |          3.60 |       0.04x |     -96.22% |
| ryml_yaml_tree_inplace_reserve                   |  307.36 |  26.71x | 2571.15% |          3.57 |       0.04x |     -96.26% |
| ryml_yaml_tree_inplace                           |  304.85 |  26.49x | 2549.31% |          3.60 |       0.04x |     -96.23% |
| ryml_yaml_tree_arena_nofilter_reserve            |  300.81 |  26.14x | 2514.19% |          3.64 |       0.04x |     -96.17% |
| ryml_yaml_tree_arena_nofilter                    |  299.36 |  26.02x | 2501.56% |          3.66 |       0.04x |     -96.16% |
| ryml_yaml_tree_arena_reuse_reserve               |  299.90 |  26.06x | 2506.29% |          3.66 |       0.04x |     -96.16% |
| ryml_yaml_tree_arena_reuse                       |  301.18 |  26.17x | 2517.36% |          3.64 |       0.04x |     -96.18% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  299.09 |  25.99x | 2499.23% |          3.67 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_reuse_nofilter              |  300.39 |  26.11x | 2510.52% |          3.65 |       0.04x |     -96.17% |
| ryml_yaml_tree_arena_reserve                     |  298.97 |  25.98x | 2498.19% |          3.67 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena                             |  300.45 |  26.11x | 2511.06% |          3.65 |       0.04x |     -96.17% |
| libyaml_arena                                    |   71.31 |   6.20x |  519.74% |         15.37 |       0.16x |     -83.86% |
| libyaml_arena_reuse                              |   74.24 |   6.45x |  545.18% |         14.77 |       0.15x |     -84.50% |
| libfyaml_arena                                   |  105.02 |   9.13x |  812.67% |         10.44 |       0.11x |     -89.04% |
| yamlcpp_arena                                    |   11.51 |   1.00x |    0.00% |         95.27 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

