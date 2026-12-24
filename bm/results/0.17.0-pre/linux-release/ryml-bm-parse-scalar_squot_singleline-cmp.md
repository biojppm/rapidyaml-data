## parse benchmark: scalar_squot_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_squot_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_squot_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_squot_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_squot_singleline-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_squot_singleline-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_squot_singleline: MB/s](./ryml-bm-parse-scalar_squot_singleline-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_squot_singleline-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_squot_singleline: CPU time](./ryml-bm-parse-scalar_squot_singleline-cmp-cpu_time_ms.png)](./ryml-bm-parse-scalar_squot_singleline-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                            parse benchmark: scalar_squot_singleline                            |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  531.50 |  33.18x | 3218.14% |          0.01 |       0.03x |     -96.99% |
| ryml.ievt_noresize  |  578.74 |  36.13x | 3513.08% |          0.01 |       0.03x |     -97.23% |
| ryml.tree           |  546.13 |  34.09x | 3309.47% |          0.01 |       0.03x |     -97.07% |
| libyaml_arena       |   89.44 |   5.58x |  458.36% |          0.05 |       0.18x |     -82.09% |
| libyaml_arena_reuse |   90.01 |   5.62x |  461.92% |          0.05 |       0.18x |     -82.20% |
| libfyaml_arena      |   63.31 |   3.95x |  295.26% |          0.08 |       0.25x |     -74.70% |
| yamlcpp_arena       |   16.02 |   1.00x |    0.00% |          0.30 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

