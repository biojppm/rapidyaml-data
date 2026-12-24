## parse benchmark: cjk-plain

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-cjk-plain-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-cjk-plain-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: cjk-plain

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-cjk-plain-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-cjk-plain-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-plain: MB/s](./ryml-bm-parse-cjk-plain-all-mega_bytes_per_second.png)](./ryml-bm-parse-cjk-plain-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-plain: CPU time](./ryml-bm-parse-cjk-plain-all-cpu_time_ms.png)](./ryml-bm-parse-cjk-plain-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: cjk-plain                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  366.94 |  31.19x | 3018.52% |          0.85 |       0.03x |     -96.79% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  179.13 |  15.22x | 1422.37% |          1.75 |       0.07x |     -93.43% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  359.39 |  30.54x | 2954.36% |          0.87 |       0.03x |     -96.73% |
| ryml_yaml_ievt_resize_inplace_reuse              |  326.28 |  27.73x | 2672.98% |          0.96 |       0.04x |     -96.39% |
| ryml_yaml_ievt_resize_inplace_reserve            |  346.55 |  29.45x | 2845.25% |          0.90 |       0.03x |     -96.60% |
| ryml_yaml_ievt_resize_inplace                    |  187.56 |  15.94x | 1494.00% |          1.67 |       0.06x |     -93.73% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  378.93 |  32.20x | 3120.38% |          0.83 |       0.03x |     -96.89% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  127.00 |  10.79x |  979.37% |          2.46 |       0.09x |     -90.74% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  380.12 |  32.31x | 3130.51% |          0.82 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  379.71 |  32.27x | 3127.01% |          0.82 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  380.38 |  32.33x | 3132.76% |          0.82 |       0.03x |     -96.91% |
| ryml_yaml_ievt_noresize_inplace                  |  189.17 |  16.08x | 1507.70% |          1.65 |       0.06x |     -93.78% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  362.39 |  30.80x | 2979.84% |          0.86 |       0.03x |     -96.75% |
| ryml_yaml_tree_inplace_nofilter                  |  362.80 |  30.83x | 2983.30% |          0.86 |       0.03x |     -96.76% |
| ryml_yaml_tree_inplace_reuse_reserve             |  365.85 |  31.09x | 3009.27% |          0.86 |       0.03x |     -96.78% |
| ryml_yaml_tree_inplace_reuse                     |  365.97 |  31.10x | 3010.22% |          0.86 |       0.03x |     -96.78% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  364.05 |  30.94x | 2993.98% |          0.86 |       0.03x |     -96.77% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  365.58 |  31.07x | 3006.92% |          0.86 |       0.03x |     -96.78% |
| ryml_yaml_tree_inplace_reserve                   |  364.64 |  30.99x | 2998.94% |          0.86 |       0.03x |     -96.77% |
| ryml_yaml_tree_inplace                           |  364.80 |  31.00x | 3000.31% |          0.86 |       0.03x |     -96.77% |
| ryml_yaml_tree_arena_nofilter_reserve            |  339.76 |  28.88x | 2787.54% |          0.92 |       0.03x |     -96.54% |
| ryml_yaml_tree_arena_nofilter                    |  358.22 |  30.44x | 2944.43% |          0.87 |       0.03x |     -96.72% |
| ryml_yaml_tree_arena_reuse_reserve               |  358.47 |  30.47x | 2946.56% |          0.87 |       0.03x |     -96.72% |
| ryml_yaml_tree_arena_reuse                       |  347.53 |  29.54x | 2853.58% |          0.90 |       0.03x |     -96.61% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  358.41 |  30.46x | 2945.99% |          0.87 |       0.03x |     -96.72% |
| ryml_yaml_tree_arena_reuse_nofilter              |  358.08 |  30.43x | 2943.18% |          0.87 |       0.03x |     -96.71% |
| ryml_yaml_tree_arena_reserve                     |  359.53 |  30.56x | 2955.54% |          0.87 |       0.03x |     -96.73% |
| ryml_yaml_tree_arena                             |  359.12 |  30.52x | 2952.07% |          0.87 |       0.03x |     -96.72% |
| libyaml_arena                                    |  126.43 |  10.75x |  974.52% |          2.48 |       0.09x |     -90.69% |
| libyaml_arena_reuse                              |  130.78 |  11.11x | 1011.43% |          2.39 |       0.09x |     -91.00% |
| libfyaml_arena                                   |    1.96 |   0.17x |  -83.37% |        159.99 |       6.01x |     501.38% |
| yamlcpp_arena                                    |   11.77 |   1.00x |    0.00% |         26.60 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

