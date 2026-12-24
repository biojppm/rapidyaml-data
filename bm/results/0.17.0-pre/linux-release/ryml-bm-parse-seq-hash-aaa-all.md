## parse benchmark: seq-hash-aaa

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-hash-aaa-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-hash-aaa-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-hash-aaa

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-hash-aaa-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-hash-aaa-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-hash-aaa: MB/s](./ryml-bm-parse-seq-hash-aaa-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-hash-aaa-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-hash-aaa: CPU time](./ryml-bm-parse-seq-hash-aaa-all-cpu_time_ms.png)](./ryml-bm-parse-seq-hash-aaa-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                parse benchmark: seq-hash-aaa                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  319.36 |  28.94x | 2793.93% |          3.44 |       0.03x |     -96.54% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  163.07 |  14.78x | 1377.64% |          6.75 |       0.07x |     -93.23% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  319.64 |  28.96x | 2796.48% |          3.44 |       0.03x |     -96.55% |
| ryml_yaml_ievt_resize_inplace_reuse              |  321.05 |  29.09x | 2809.22% |          3.43 |       0.03x |     -96.56% |
| ryml_yaml_ievt_resize_inplace_reserve            |  321.57 |  29.14x | 2813.91% |          3.42 |       0.03x |     -96.57% |
| ryml_yaml_ievt_resize_inplace                    |  164.11 |  14.87x | 1387.07% |          6.70 |       0.07x |     -93.28% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  333.51 |  30.22x | 2922.18% |          3.30 |       0.03x |     -96.69% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  111.76 |  10.13x |  912.69% |          9.84 |       0.10x |     -90.13% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  333.67 |  30.24x | 2923.61% |          3.30 |       0.03x |     -96.69% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  332.25 |  30.11x | 2910.72% |          3.31 |       0.03x |     -96.68% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  332.58 |  30.14x | 2913.68% |          3.31 |       0.03x |     -96.68% |
| ryml_yaml_ievt_noresize_inplace                  |  164.04 |  14.86x | 1386.49% |          6.71 |       0.07x |     -93.27% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  310.44 |  28.13x | 2713.09% |          3.54 |       0.04x |     -96.45% |
| ryml_yaml_tree_inplace_nofilter                  |  311.91 |  28.26x | 2726.39% |          3.53 |       0.04x |     -96.46% |
| ryml_yaml_tree_inplace_reuse_reserve             |  311.92 |  28.27x | 2726.52% |          3.53 |       0.04x |     -96.46% |
| ryml_yaml_tree_inplace_reuse                     |  312.92 |  28.36x | 2735.57% |          3.52 |       0.04x |     -96.47% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  314.21 |  28.47x | 2747.26% |          3.50 |       0.04x |     -96.49% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  313.28 |  28.39x | 2738.87% |          3.51 |       0.04x |     -96.48% |
| ryml_yaml_tree_inplace_reserve                   |  313.41 |  28.40x | 2740.04% |          3.51 |       0.04x |     -96.48% |
| ryml_yaml_tree_inplace                           |  315.10 |  28.55x | 2755.34% |          3.49 |       0.04x |     -96.50% |
| ryml_yaml_tree_arena_nofilter_reserve            |  308.71 |  27.97x | 2697.38% |          3.56 |       0.04x |     -96.43% |
| ryml_yaml_tree_arena_nofilter                    |  308.52 |  27.96x | 2695.66% |          3.57 |       0.04x |     -96.42% |
| ryml_yaml_tree_arena_reuse_reserve               |  295.19 |  26.75x | 2574.87% |          3.73 |       0.04x |     -96.26% |
| ryml_yaml_tree_arena_reuse                       |  306.93 |  27.81x | 2681.27% |          3.58 |       0.04x |     -96.40% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  307.34 |  27.85x | 2684.97% |          3.58 |       0.04x |     -96.41% |
| ryml_yaml_tree_arena_reuse_nofilter              |  308.82 |  27.98x | 2698.42% |          3.56 |       0.04x |     -96.43% |
| ryml_yaml_tree_arena_reserve                     |  307.91 |  27.90x | 2690.15% |          3.57 |       0.04x |     -96.42% |
| ryml_yaml_tree_arena                             |  308.20 |  27.93x | 2692.80% |          3.57 |       0.04x |     -96.42% |
| libyaml_arena                                    |   97.35 |   8.82x |  782.19% |         11.30 |       0.11x |     -88.66% |
| libyaml_arena_reuse                              |   99.89 |   9.05x |  805.19% |         11.01 |       0.11x |     -88.95% |
| libfyaml_arena                                   |   98.31 |   8.91x |  790.84% |         11.19 |       0.11x |     -88.77% |
| yamlcpp_arena                                    |   11.04 |   1.00x |    0.00% |         99.68 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

