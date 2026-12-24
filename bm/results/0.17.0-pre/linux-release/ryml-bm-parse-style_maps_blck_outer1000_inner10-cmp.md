## parse benchmark: style_maps_blck_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_blck_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_blck_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_blck_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner10-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner10-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner10: MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner10-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner10-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner10: CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner10-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner10-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                       parse benchmark: style_maps_blck_outer1000_inner10                       |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  122.80 |  28.57x | 2757.49% |          0.72 |       0.03x |     -96.50% |
| ryml.ievt_noresize  |  133.84 |  31.14x | 3014.37% |          0.66 |       0.03x |     -96.79% |
| ryml.tree           |  119.35 |  27.77x | 2677.20% |          0.74 |       0.04x |     -96.40% |
| libyaml_arena       |   26.33 |   6.13x |  512.72% |          3.38 |       0.16x |     -83.68% |
| libyaml_arena_reuse |   36.68 |   8.54x |  753.55% |          2.42 |       0.12x |     -88.28% |
| libfyaml_arena      |   13.07 |   3.04x |  204.18% |          6.80 |       0.33x |     -67.12% |
| yamlcpp_arena       |    4.30 |   1.00x |    0.00% |         20.69 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

