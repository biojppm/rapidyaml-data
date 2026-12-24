## parse benchmark: c2-dense-dquo

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-c2-dense-dquo-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-c2-dense-dquo-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: c2-dense-dquo

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-c2-dense-dquo-cmp-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-c2-dense-dquo-cmp-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-c2-dense-dquo: MB/s](./ryml-bm-parse-c2-dense-dquo-cmp-mega_bytes_per_second.png)](./ryml-bm-parse-c2-dense-dquo-cmp-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-c2-dense-dquo: CPU time](./ryml-bm-parse-c2-dense-dquo-cmp-cpu_time_ms.png)](./ryml-bm-parse-c2-dense-dquo-cmp-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------+
|                                 parse benchmark: c2-dense-dquo                                 |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| function            |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml.ievt_resize    |  699.90 |  38.83x | 3783.26% |          0.96 |       0.03x |     -97.42% |
| ryml.ievt_noresize  |  639.88 |  35.50x | 3450.27% |          1.05 |       0.03x |     -97.18% |
| ryml.tree           |  614.85 |  34.11x | 3311.38% |          1.09 |       0.03x |     -97.07% |
| libyaml_arena       |  126.84 |   7.04x |  603.75% |          5.29 |       0.14x |     -85.79% |
| libyaml_arena_reuse |  130.28 |   7.23x |  622.81% |          5.15 |       0.14x |     -86.17% |
| libfyaml_arena      |    0.91 |   0.05x |  -94.95% |        737.73 |      19.82x |    1881.93% |
| yamlcpp_arena       |   18.02 |   1.00x |    0.00% |         37.22 |       1.00x |       0.00% |
+---------------------+---------+---------+----------+---------------+-------------+-------------+
```

