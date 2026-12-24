## parse benchmark: style_maps_flow_outer1000_inner10_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner10_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner10_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner10_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner10_json: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner10_json: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-cmp-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                    parse benchmark: style_maps_flow_outer1000_inner10_json                     |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  109.88 |  30.34x | 2933.82% |          0.66 |       0.03x |     -96.70% |
| ryml.ievt_noresize  |  124.70 |  34.43x | 3343.05% |          0.58 |       0.03x |     -97.10% |
| ryml.tree           |  110.10 |  30.40x | 2939.99% |          0.66 |       0.03x |     -96.71% |
| libyaml_arena       |   25.07 |   6.92x |  592.17% |          2.91 |       0.14x |     -85.55% |
| libyaml_arena_reuse |   26.20 |   7.23x |  623.42% |          2.78 |       0.14x |     -86.18% |
| libfyaml_arena      |   10.50 |   2.90x |  189.88% |          6.94 |       0.34x |     -65.50% |
| yamlcpp_arena       |    3.62 |   1.00x |    0.00% |         20.13 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

