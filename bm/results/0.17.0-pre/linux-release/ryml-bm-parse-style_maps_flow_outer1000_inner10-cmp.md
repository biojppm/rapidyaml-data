## parse benchmark: style_maps_flow_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner10-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner10-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner10: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner10-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner10-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner10: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner10-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner10-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                       parse benchmark: style_maps_flow_outer1000_inner10                       |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  109.46 |  29.43x | 2843.44% |          0.67 |       0.03x |     -96.60% |
| ryml.ievt_noresize  |  123.23 |  33.14x | 3213.84% |          0.59 |       0.03x |     -96.98% |
| ryml.tree           |  109.90 |  29.55x | 2855.32% |          0.66 |       0.03x |     -96.62% |
| libyaml_arena       |   25.86 |   6.95x |  595.46% |          2.82 |       0.14x |     -85.62% |
| libyaml_arena_reuse |   27.41 |   7.37x |  636.98% |          2.66 |       0.14x |     -86.43% |
| libfyaml_arena      |   10.43 |   2.80x |  180.42% |          6.99 |       0.36x |     -64.34% |
| yamlcpp_arena       |    3.72 |   1.00x |    0.00% |         19.60 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

